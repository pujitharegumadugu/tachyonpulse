import asyncio
import inspect
import time

async def sample_coroutine():
    print("Coroutine Started")

    await asyncio.sleep(2)

    print("Coroutine Resumed")

    await asyncio.sleep(1)

    print("Coroutine Completed")


async def main():

    print("TachyonPulse Coroutine Monitor")
    print("-" * 40)

    coroutine = sample_coroutine()

    print("Initial State:",
          inspect.getcoroutinestate(coroutine))

    task = asyncio.create_task(coroutine)

    await asyncio.sleep(0.5)

    print("During Execution:",
          inspect.getcoroutinestate(coroutine))

    start_time = time.perf_counter()

    await task

    end_time = time.perf_counter()

    print("Final State:",
          inspect.getcoroutinestate(coroutine))

    print("Execution Time:",
          round(end_time - start_time, 2), "seconds")


if __name__ == "__main__":
    asyncio.run(main())