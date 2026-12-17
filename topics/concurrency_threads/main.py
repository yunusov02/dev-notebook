"""asyncio: one by one vs at the same time.

Run: python main.py
"""

import asyncio
import time


async def fetch_data(second: int):
    print("fetching data...")

    await asyncio.sleep(second)

    print("data fetched")
    return second


async def one_by_one():
    # each await waits for the end before the next one starts: 1 + 2 + 3 = 6 s
    await fetch_data(1)
    await fetch_data(2)
    await fetch_data(3)


async def together():
    # gather starts all of them, so we wait only for the slowest: 3 s
    results = await asyncio.gather(fetch_data(1), fetch_data(2), fetch_data(3))
    print("results:", results)          # same order as the arguments


async def main():

    for func in (one_by_one, together):
        start = time.perf_counter()
        await func()
        print(f"{func.__name__}: {time.perf_counter() - start:.2f} seconds\n")


if __name__ == "__main__":
    asyncio.run(main())
