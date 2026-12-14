import asyncio
import time


async def fetch_data(second: int):
    print("fetching data...")

    await asyncio.sleep(second)

    print("data fetched")
    

# async def main():
    
#     start = time.perf_counter()
    
#     await fetch_data(2)
#     await fetch_data(3)
    
#     print(f"Total time taken: {time.perf_counter() - start} seconds")



async def main():
    
    start = time.perf_counter()
    
    task1 = asyncio.create_task(fetch_data(2))
    task2 = asyncio.create_task(fetch_data(3))
    task3 = asyncio.create_task(fetch_data(4))
    
    await task1
    await task2
    await task3
    
    
    await asyncio.gather(task1, task2, task3)
    
    print(f"Total time taken: {time.perf_counter() - start} seconds")
    
    
asyncio.run(main())
