
"""
TachyonPulse - Hung Process Detector

Monitors a FastAPI health endpoint and triggers
a one-shot diagnostic snapshot when the health check times out.
"""

import time
import json
import requests
import psutil

from snapshot_trigger import SnapshotTrigger


HEALTH_URL = "http://127.0.0.1:8000/health"
DEBUG_URL = "http://127.0.0.1:8000/debug/snapshot"

CHECK_INTERVAL = 3
TIMEOUT_SECONDS = 2
DEBUG_TIMEOUT_SECONDS = 5


def save_snapshot(metadata):
    """Save timeout metadata and diagnostic stack information."""

    filename = "hung_process_snapshot.txt"

    with open(filename, "a", encoding="utf-8") as file:

        file.write("\n" + "=" * 60 + "\n")
        file.write("TACHYONPULSE HUNG PROCESS SNAPSHOT\n")
        file.write("=" * 60 + "\n")

        # Save timeout metadata
        file.write("\n--- TIMEOUT METADATA ---\n")

        for key, value in metadata.items():
            file.write(f"{key}: {value}\n")

        # Request diagnostic information from FastAPI
        file.write("\n--- THREAD AND COROUTINE DIAGNOSTICS ---\n")

        try:
            response = requests.get(
                DEBUG_URL,
                timeout=DEBUG_TIMEOUT_SECONDS
            )

            response.raise_for_status()

            diagnostic_data = response.json()

            file.write(
                json.dumps(diagnostic_data, indent=4)
            )

            file.write("\n")

            print("[TachyonPulse] Diagnostic stack data captured.")

        except requests.exceptions.RequestException as error:

            file.write(
                f"Diagnostic endpoint request failed: {error}\n"
            )

            print(
                "[TachyonPulse] Could not retrieve diagnostic data:",
                error
            )

        except ValueError as error:

            file.write(
                f"Could not decode diagnostic JSON: {error}\n"
            )

            print(
                "[TachyonPulse] Invalid diagnostic response:",
                error
            )

    print(f"[TachyonPulse] Snapshot saved: {filename}")


def monitor_health(target_pid):
    """Continuously monitor the FastAPI health endpoint."""

    trigger = SnapshotTrigger(save_snapshot)

    print("\nTachyonPulse Hung Process Detector")
    print("-" * 40)
    print("Monitoring:", HEALTH_URL)
    print("Diagnostic endpoint:", DEBUG_URL)
    print("Target PID:", target_pid)
    print("Press CTRL+C to stop monitoring.\n")

    while True:

        try:
            response = requests.get(
                HEALTH_URL,
                timeout=TIMEOUT_SECONDS
            )

            response.raise_for_status()

            if trigger.is_triggered:
                trigger.on_recovery()

            print("[HEALTHY] Target application responding.")

        except requests.exceptions.Timeout:

            print("[TIMEOUT] Health check timed out.")

            trigger.on_timeout(
                reason="FastAPI health check timeout",
                target_pid=target_pid,
                timeout_seconds=TIMEOUT_SECONDS
            )

        except requests.exceptions.RequestException as error:

            print("[ERROR] Health check failed:", error)

        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":

    import argparse

    parser = argparse.ArgumentParser(
        description="TachyonPulse Hung Process Detector"
    )

    parser.add_argument(
        "--pid",
        type=int,
        required=True,
        help="PID of the FastAPI target process"
    )

    args = parser.parse_args()

    try:
        process = psutil.Process(args.pid)

        print("Target process:", process.name())

        monitor_health(args.pid)

    except psutil.NoSuchProcess:
        print("Error: Target process does not exist.")

    except KeyboardInterrupt:
        print("\nTachyonPulse monitoring stopped.")
