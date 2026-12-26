
import asyncio
import time


async def task_one():
    print("Task One Started")
    await asyncio.sleep(2)
    print("Task One Completed")


async def task_two():
    print("Task Two Started")
    await asyncio.sleep(3)
    print("Task Two Completed")


async def task_three():
    print("Task Three Started")
    await asyncio.sleep(1)
    print("Task Three Completed")


async def main():
    start_time = time.time()

    await asyncio.gather(
        task_one(),
        task_two(),
        task_three()
    )

    end_time = time.time()

    print("All Tasks Completed")
    print("Total Execution Time:", round(end_time - start_time, 2), "seconds")


if __name__ == "__main__":
    asyncio.run(main())
