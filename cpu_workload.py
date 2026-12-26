
import time
import psutil

def cpu_task():
    print("CPU Workload Started")

    start_time = time.perf_counter()

    result = 0

    # Perform a bounded CPU-intensive calculation
    for number in range(1_000_000):
        result += number * number

    end_time = time.perf_counter()

    execution_time = end_time - start_time
    cpu_usage = psutil.cpu_percent(interval=1)

    print("CPU Workload Completed")
    print("Calculation Result:", result)
    print("Execution Time:", round(execution_time, 3), "seconds")
    print("CPU Usage:", cpu_usage, "%")

if __name__ == "__main__":
    cpu_task()
