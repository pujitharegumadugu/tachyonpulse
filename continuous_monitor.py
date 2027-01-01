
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
    if os.path.exists(REPORT_FILE):
        try:
            with open(REPORT_FILE, "r") as file:
                history = json.load(file)
        except (json.JSONDecodeError, OSError):
            history = []
    else:
        history = []

    metrics = collect_metrics()
    history.append(metrics)

    # Keep the latest 500 records
    history = history[-500:]

    with open(REPORT_FILE, "w") as file:
        json.dump(history, file, indent=4)

    print("New performance record saved:", metrics)


if __name__ == "__main__":
    print("TachyonPulse Continuous Monitoring Started")

    try:
        while True:
            save_metrics()
            time.sleep(5)

    except KeyboardInterrupt:
        print("\nContinuous Monitoring Stopped")
