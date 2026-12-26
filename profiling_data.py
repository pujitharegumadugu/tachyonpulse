
import asyncio
import psutil
import threading
import time
import json
import os
from datetime import datetime, timezone


def collect_system_data():
    return {
        "cpu_usage": psutil.cpu_percent(interval=0.2),
        "memory_usage": psutil.virtual_memory().percent
    }


def collect_process_data():
    process = psutil.Process()

    return {
        "process_id": process.pid,
        "process_name": process.name(),
        "memory_mb": round(
            process.memory_info().rss / (1024 * 1024), 2
        ),
        "thread_count": process.num_threads()
    }


def collect_thread_data():
    thread_list = []

    for thread in threading.enumerate():
        thread_list.append({
            "thread_name": thread.name,
            "thread_id": thread.ident,
            "is_alive": thread.is_alive()
        })

    return thread_list


async def sample_async_task(name, delay):
    start = time.perf_counter()

    await asyncio.sleep(delay)

    return {
        "task_name": name,
        "status": "Completed",
        "execution_time": round(
            time.perf_counter() - start, 3
        )
    }


async def collect_async_data():
    tasks = [
        asyncio.create_task(
            sample_async_task("Task-One", 1)
        ),
        asyncio.create_task(
            sample_async_task("Task-Two", 2)
        ),
        asyncio.create_task(
            sample_async_task("Task-Three", 3)
        )
    ]

    return await asyncio.gather(*tasks)


async def main():
    print("=" * 45)
    print("TACHYONPULSE PROFILING DATA COLLECTOR")
    print("=" * 45)

    start_time = time.perf_counter()

    system_data = collect_system_data()
    process_data = collect_process_data()
    thread_data = collect_thread_data()
    async_data = await collect_async_data()

    profiling_data = {
        "project": "TachyonPulse",
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat(),
        "system": system_data,
        "process": process_data,
        "threads": thread_data,
        "async_tasks": async_data
    }

    profiling_data["collection_duration"] = round(
        time.perf_counter() - start_time, 3
    )

    os.makedirs("reports", exist_ok=True)

    file_path = os.path.join(
        "reports", "profiling_report.json"
    )

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(profiling_data, file, indent=4)

    print("\nProfiling Data Collected Successfully")
    print("Report Saved:", file_path)
    print("\n--- PROFILING SUMMARY ---")
    print(json.dumps(profiling_data, indent=4))


if __name__ == "__main__":
    asyncio.run(main())
