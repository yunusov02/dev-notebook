"""ProcessPoolExecutor: send big pieces of work, not single numbers.

Every argument and every result is pickled and copied between processes.
With one tiny task per number, the copying costs more than the work itself.

Run: python processes.py
"""

import time
from concurrent.futures import ProcessPoolExecutor

N = 10_000_000


def square(x: int) -> int:
    return x * x


def sum_squares(r: range) -> int:
    return sum(x * x for x in r)        # the whole chunk of work, in the child


def many_small_tasks(n: int, workers: int) -> int:
    # n results travel back to the parent. chunksize only sends them in packs.
    with ProcessPoolExecutor(max_workers=workers) as ex:
        return sum(ex.map(square, range(n), chunksize=1000))


def few_big_tasks(n: int, workers: int) -> int:
    step = n // workers
    parts = [range(i, min(i + step, n)) for i in range(0, n, step)]

    with ProcessPoolExecutor(max_workers=workers) as ex:
        return sum(ex.map(sum_squares, parts))   # only a few ints come back


# Child processes import this file. Without this check they would start pools too.
if __name__ == "__main__":
    start = time.perf_counter()
    sum_squares(range(N))
    print(f"{'one process':<17} {time.perf_counter() - start:.2f} s")

    for func in (many_small_tasks, few_big_tasks):
        start = time.perf_counter()
        func(N, workers=2)
        print(f"{func.__name__:<17} {time.perf_counter() - start:.2f} s")
