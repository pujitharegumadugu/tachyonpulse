
import time
import json
import os
from datetime import datetime, timezone


def database_task():
    time.sleep(0.20)


def service_task():
    time.sleep(0.35)


def worker_task():
    time.sleep(0.15)


def measure_function(function):
    start_time = time.perf_counter()

    function()

    end_time = time.perf_counter()

    return round((end_time - start_time) * 1000, 2)


def capture_function_profile():
    functions = {
        "database_task": database_task,
        "service_task": service_task,
        "worker_task": worker_task
    }

    results = {}

    for name, function in functions.items():
        results[name] = measure_function(function)

    return results


def compare_profiles(before, after):
    comparison = {}

    for name in before:
        difference = round(after[name] - before[name], 2)

        if difference > 0:
            status = "Slower"
        elif difference < 0:
            status = "Faster"
        else:
            status = "Unchanged"

        comparison[name] = {
            "before_ms": before[name],
            "after_ms": after[name],
            "difference_ms": difference,
            "status": status
        }

    return comparison


print("TachyonPulse Function-Level Profiler")

print("\nCapturing first function profile...")
before = capture_function_profile()

print("Waiting for second profiling run...")
time.sleep(2)

print("\nCapturing second function profile...")
after = capture_function_profile()

comparison = compare_profiles(before, after)

report = {
    "project": "TachyonPulse",
    "timestamp": datetime.now(timezone.utc).isoformat(),
    "unit": "milliseconds",
    "function_comparison": comparison
}

os.makedirs("reports", exist_ok=True)

with open("reports/function_profile_report.json", "w") as file:
    json.dump(report, file, indent=4)

print("\nFunction-Level Comparison:")
print(json.dumps(report, indent=4))

print("\nFunction profiling completed successfully!")
