
import psutil
import time
import json
import os
from datetime import datetime, timezone


def capture_snapshot():
    process = psutil.Process()

    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "cpu_usage": psutil.cpu_percent(interval=1),
        "memory_usage": psutil.virtual_memory().percent,
        "process_memory_mb": round(
            process.memory_info().rss / (1024 * 1024), 2
        ),
        "active_threads": process.num_threads()
    }


def compare_snapshots(before, after):
    comparison = {}

    for key in [
        "cpu_usage",
        "memory_usage",
        "process_memory_mb",
        "active_threads"
    ]:
        comparison[key] = round(after[key] - before[key], 2)

    return comparison


print("TachyonPulse Differential Profiler")
print("Capturing first snapshot...")

before = capture_snapshot()

print("First snapshot completed.")
print("Waiting for 5 seconds...")

time.sleep(5)

print("Capturing second snapshot...")

after = capture_snapshot()

difference = compare_snapshots(before, after)

report = {
    "project": "TachyonPulse",
    "before": before,
    "after": after,
    "difference": difference
}

os.makedirs("reports", exist_ok=True)

with open("reports/differential_report.json", "w") as file:
    json.dump(report, file, indent=4)

print("\nDifferential Analysis Result:")
print(json.dumps(report, indent=4))
print("\nReport saved successfully.")
