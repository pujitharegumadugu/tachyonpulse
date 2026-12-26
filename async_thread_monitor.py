
import asyncio
import threading
import inspect
import psutil
import time


# Asynchronous worker tasks
async def async_task(name, delay):
    print(f"{name} Started")
    await asyncio.sleep(delay)
    print(f"{name} Completed")


# Monitor asynchronous tasks
async def monitor_async_tasks(tasks):
    print("\n--- ASYNC TASK MONITOR ---")

    for task in tasks:
        print("Task Name:", task.get_name())
        print("Task Status:", task._state)

        coroutine = task.get_coro()
        print(
            "Coroutine State:",
            inspect.getcoroutinestate(coroutine)
        )

        print("-" * 35)


# Monitor Python threads
def monitor_python_threads():
    print("\n--- PYTHON THREAD MONITOR ---")

    print("Active Threads:", threading.active_count())

    for thread in threading.enumerate():
        print("Thread Name:", thread.name)
        print("Thread ID:", thread.ident)
        print("Thread Active:", thread.is_alive())
        print("-" * 35)


# Monitor operating-system threads
def monitor_os_threads():
    print("\n--- OS THREAD MONITOR ---")

    process = psutil.Process()

    for thread in process.threads():
        print("OS Thread ID:", thread.id)
        print("User CPU Time:", round(thread.user_time, 4))
        print("System CPU Time:", round(thread.system_time, 4))
        print("-" * 35)


# Main program
async def main():
    print("=" * 45)
    print("TACHYONPULSE")
    print("ASYNC AND THREAD MONITOR")
    print("=" * 45)

    start_time = time.perf_counter()

    tasks = [
        asyncio.create_task(
            async_task("Task-One", 2),
            name="Task-One"
        ),
        asyncio.create_task(
            async_task("Task-Two", 3),
            name="Task-Two"
        ),
        asyncio.create_task(
            async_task("Task-Three", 1),
            name="Task-Three"
        )
    ]

    await asyncio.sleep(0.2)

    await monitor_async_tasks(tasks)
    monitor_python_threads()
    monitor_os_threads()

    await asyncio.gather(*tasks)

    end_time = time.perf_counter()

    print("\nAll Monitoring Tasks Completed")
    print("Total Execution Time:",
          round(end_time - start_time, 2), "seconds")


if __name__ == "__main__":
    asyncio.run(main())
