"""Threads vs processes for CPU-bound and I/O-bound work.

Threads help with I/O, because a waiting thread releases the GIL.
Threads do not help with pure-Python CPU work, because only the thread that
holds the GIL runs. Processes do help, because each one has its own GIL.

Run: python cpu_work.py
"""

import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor


def cpu(_=None, n=10_000_000):

    s = 0

    for i in range(n):
        s += i

    return s


def io(_=None):
    time.sleep(1)


def measure(name, run):
    start = time.perf_counter()
    run()
    print(f"{name:<15} {time.perf_counter() - start:.2f} s")


def in_pool(executor_class, func):
    with executor_class(max_workers=4) as executor:
        list(executor.map(func, range(4)))


if __name__ == "__main__":
    measure("CPU one by one", lambda: [cpu() for _ in range(4)])
    measure("CPU threads", lambda: in_pool(ThreadPoolExecutor, cpu))
    measure("CPU processes", lambda: in_pool(ProcessPoolExecutor, cpu))

    measure("I/O one by one", lambda: [io() for _ in range(4)])
    measure("I/O threads", lambda: in_pool(ThreadPoolExecutor, io))
