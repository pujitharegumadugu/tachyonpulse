import asyncio
import inspect
import time


async def database_task():
    print("Database Task Started")
    await asyncio.sleep(2)
    print("Database Task Completed")


async def service_task():
    print("Service Task Started")
    await database_task()
    print("Service Task Completed")


async def controller_task():
    print("Controller Task Started")
    await service_task()
    print("Controller Task Completed")


def display_await_chain(coroutine):
    print("\nTachyonPulse Await Chain Inspector")
    print("-" * 40)

    current = coroutine
    level = 1

    while current is not None:
        frame = current.cr_frame

        if frame is None:
            break

        print(
            f"Level {level}: "
            f"{frame.f_code.co_name}"
        )

        current = current.cr_await

        if inspect.iscoroutine(current):
            level += 1
        else:
            break


async def main():

    print("TachyonPulse Await Chain Explorer")
    print("=" * 40)

    coroutine = controller_task()

    task = asyncio.create_task(coroutine)

    await asyncio.sleep(0.5)

    display_await_chain(coroutine)

    start_time = time.perf_counter()

    await task

    end_time = time.perf_counter()

    print("\nAll Tasks Completed")
    print(
        "Execution Time:",
        round(end_time - start_time, 2),
        "seconds"
    )


if __name__ == "__main__":
    asyncio.run(main())