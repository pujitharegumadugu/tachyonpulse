
import psutil
import traceback
import time

def collect_stack_trace():
    print("\n--- CURRENT PROCESS STACK TRACE ---")
    stack = traceback.format_stack()
    print("".join(stack))

def profile_process(pid):
    print("\nTachyonPulse PID Profiler")
    print("-" * 40)

    try:
        process = psutil.Process(pid)

        print("Process ID:", process.pid)
        print("Process Name:", process.name())
        print("Process Status:", process.status())
        print("CPU Usage:", process.cpu_percent(interval=1), "%")
        print("Memory Usage:", process.memory_info().rss / (1024 * 1024), "MB")

        collect_stack_trace()

        print("\nProfiling Information Collected")

    except psutil.NoSuchProcess:
        print("Error: Process does not exist.")

    except psutil.AccessDenied:
        print("Error: Access denied.")

if __name__ == "__main__":
    target_pid = psutil.Process().pid

    print("Starting TachyonPulse Profiling...")
    profile_process(target_pid)
