
import psutil
import time
import asyncio

def system_monitor():
    print("\n--- SYSTEM MONITOR ---")
    print("CPU Usage:", psutil.cpu_percent(interval=1), "%")
    print("Memory Usage:", psutil.virtual_memory().percent, "%")

def process_monitor():
    print("\n--- PROCESS MONITOR ---")

    count = 0

    for process in psutil.process_iter(["pid", "name"]):
        try:
            print(
                "PID:", process.info["pid"],
                "| Name:", process.info["name"]
            )
            count += 1

            if count == 5:
                break

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

async def async_test():
    print("\n--- ASYNC WORKLOAD TEST ---")

    start = time.perf_counter()

    await asyncio.gather(
        asyncio.sleep(1),
        asyncio.sleep(2),
        asyncio.sleep(3)
    )

    duration = time.perf_counter() - start

    print("Async Tasks Completed")
    print("Execution Time:", round(duration, 2), "seconds")

def main():
    print("================================")
    print("       TACHYONPULSE")
    print("       WEEK 1 TEST")
    print("================================")

    system_monitor()
    process_monitor()

    asyncio.run(async_test())

    print("\nWeek 1 Testing Completed!")

if __name__ == "__main__":
    main()
