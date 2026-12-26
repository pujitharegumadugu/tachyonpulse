import asyncio
import time

async def task_one():
    print("Task One: Started")
    await asyncio.sleep(2)
    print("Task One: Completed")

async def task_two():
    print("Task Two: Started")
    await asyncio.sleep(3)
    print("Task Two: Completed")

async def task_three():
    print("Task Three: Started")
    await asyncio.sleep(1)
    print("Task Three: Completed")

async def main():

    print("TachyonPulse Async Walker")
    print("-------------------------")

    start_time = time.perf_counter()

    tasks = [
        asyncio.create_task(task_one()),
        asyncio.create_task(task_two()),
        asyncio.create_task(task_three())
    ]

    for task in asyncio.as_completed(tasks):
        await task
        print("An asynchronous task has finished.")

    end_time = time.perf_counter()

    print("-------------------------")
    print("All tasks completed")
    print("Total time:", round(end_time - start_time, 2), "seconds")

if __name__ == "__main__":
    asyncio.run(main())