import sys
import threading
import traceback
import asyncio
from fastapi import FastAPI
import time
import psutil

app = FastAPI(title="TachyonPulse Target Simulator")

@app.get("/")
def home():
    return {
        "project": "TachyonPulse",
        "application": "Target Workload Simulator",
        "status": "Running"
    }

@app.get("/health")
def health():
    return {
        "status": "Healthy",
        "timestamp": time.time()
    }

@app.get("/system")
def system():
    return {
        "cpu_usage": psutil.cpu_percent(interval=0.2),
        "memory_usage": psutil.virtual_memory().percent
    }
@app.get("/cpu")
def cpu_workload():
    start_time = time.perf_counter()

    result = 0
    for number in range(500_000):
        result += number * number

    execution_time = time.perf_counter() - start_time

    return {
        "task": "CPU Workload Simulation",
        "result": result,
        "execution_time": round(execution_time, 3),
        "status": "Completed"
    }
@app.get("/async")
async def async_workload():

    async def task_one():
        await asyncio.sleep(2)
        return "Task One Completed"

    async def task_two():
        await asyncio.sleep(3)
        return "Task Two Completed"

    async def task_three():
        await asyncio.sleep(1)
        return "Task Three Completed"

    start_time = time.perf_counter()

    results = await asyncio.gather(
        task_one(),
        task_two(),
        task_three()
    )

    execution_time = time.perf_counter() - start_time

    return {
        "task": "Async Workload Simulation",
        "results": results,
        "execution_time": round(execution_time, 2),
        "status": "Completed"
    }
@app.get("/blocking")
async def blocking_workload():
    start_time = time.perf_counter()

    time.sleep(1)

    execution_time = time.perf_counter() - start_time

    return {
        "task": "Event Loop Blocking Simulation",
        "blocking_duration": round(execution_time, 2),
        "status": "Completed"
    }
@app.get("/memory")
def memory_workload():
    data = bytearray(5 * 1024 * 1024)

    allocated_memory = len(data) / (1024 * 1024)

    return {
        "task": "Memory Workload Simulation",
        "allocated_memory": allocated_memory,
        "unit": "MB",
        "status": "Completed"
    }
@app.get("/health")
def health():
    return {
        "status": "Healthy",
        "timestamp": time.time()
    }
@app.get("/health-delay")
def health_delay():
    time.sleep(10)
    return {
        "status": "Delayed response"
    }

@app.get("/debug/snapshot")
async def debug_snapshot():

    frames = sys._current_frames()
    thread_dumps = []

    for thread in threading.enumerate():
        frame = frames.get(thread.ident)

        if frame is not None:
            thread_dumps.append({
                "thread_name": thread.name,
                "thread_id": thread.ident,
                "stack_trace": "".join(
                    traceback.format_stack(frame)
                )
            })

    coroutine_dumps = []

    for task in asyncio.all_tasks():
        task_frames = task.get_stack()

        coroutine_dumps.append({
            "task_name": task.get_name(),
            "task_id": id(task),
            "stack_trace": "".join(
                line
                for frame in task_frames
                for line in traceback.format_stack(frame)
            )
        })

    return {
        "application": "TachyonPulse",
        "thread_count": len(thread_dumps),
        "coroutine_count": len(coroutine_dumps),
        "threads": thread_dumps,
        "coroutines": coroutine_dumps
    }

    return {
        "application": "TachyonPulse",
        "thread_count": len(thread_dumps),
        "coroutine_count": len(coroutine_dumps),
        "threads": thread_dumps,
        "coroutines": coroutine_dumps
    }
