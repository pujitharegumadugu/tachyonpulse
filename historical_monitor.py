
import psutil
import json
import time
import os

REPORT_DIR = "reports"
REPORT_FILE = os.path.join(
    REPORT_DIR,
    "historical_metrics.json"
)

os.makedirs(REPORT_DIR, exist_ok=True)


def collect_metrics():
    return {
        "timestamp": time.time(),
        "cpu_usage": psutil.cpu_percent(interval=1),
        "memory_usage": psutil.virtual_memory().percent
    }


def save_metrics():
    metrics = collect_metrics()

    if os.path.exists(REPORT_FILE):
        with open(REPORT_FILE, "r") as file:
            history = json.load(file)
    else:
        history = []

    history.append(metrics)

    with open(REPORT_FILE, "w") as file:
        json.dump(history, file, indent=4)

    print("Historical metrics saved:")
    print(metrics)


if __name__ == "__main__":
    save_metrics()

import psutil
import json
import time
import os

REPORT_DIR = "reports"
REPORT_FILE = os.path.join(
    REPORT_DIR,
    "historical_metrics.json"
)

os.makedirs(REPORT_DIR, exist_ok=True)


def collect_metrics():
    return {
        "timestamp": time.time(),
        "cpu_usage": psutil.cpu_percent(interval=1),
        "memory_usage": psutil.virtual_memory().percent
    }


def save_metrics():
    metrics = collect_metrics()

    if os.path.exists(REPORT_FILE):
        with open(REPORT_FILE, "r") as file:
            history = json.load(file)
    else:
        history = []

    history.append(metrics)

    with open(REPORT_FILE, "w") as file:
        json.dump(history, file, indent=4)

    print("Historical metrics saved:")
    print(metrics)


if __name__ == "__main__":
    save_metrics()
