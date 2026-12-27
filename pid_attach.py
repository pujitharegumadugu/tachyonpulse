
import argparse
import psutil

def attach_to_process(pid):

    print("\nTachyonPulse PID Attachment Engine")
    print("-" * 40)

    try:
        process = psutil.Process(pid)

        process_name = process.name()
        process_status = process.status()

        print("Process ID:", pid)
        print("Process Name:", process_name)
        print("Process Status:", process_status)

        if "python" in process_name.lower():
            print("\nPython process identified successfully!")
            print("Target process is ready for profiling integration.")

        else:
            print("\nThe selected process is not identified as Python.")

    except psutil.NoSuchProcess:
        print("Error: Process ID does not exist.")

    except psutil.AccessDenied:
        print("Error: Access denied to this process.")

    except psutil.ZombieProcess:
        print("Error: Process is no longer active.")

if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="TachyonPulse PID Attachment CLI"
    )

    parser.add_argument(
        "pid",
        type=int,
        help="Process ID of the target application"
    )

    args = parser.parse_args()

    attach_to_process(args.pid)


"""
TachyonPulse - PID Attachment Engine

Validates and retrieves metadata from a running
Python target process.
"""

import argparse
import psutil
from datetime import datetime, timezone


def attach_to_process(pid):

    print("\nTachyonPulse PID Attachment Engine")
    print("-" * 40)

    try:
        process = psutil.Process(pid)

        # Retrieve target process information
        process_name = process.name()
        process_status = process.status()
        process_memory = process.memory_info().rss
        process_create_time = process.create_time()

        # Identify Python process
        executable_name = process_name.lower()

        is_python = executable_name.startswith("python")

        metadata = {
            "pid": process.pid,
            "name": process_name,
            "status": process_status,
            "is_python": is_python,
            "memory_mb": round(
                process_memory / (1024 * 1024), 2
            ),
            "create_time": process_create_time,
            "attached_at": datetime.now(
                timezone.utc
            ).isoformat()
        }

        print("Process ID:", metadata["pid"])
        print("Process Name:", metadata["name"])
        print("Process Status:", metadata["status"])
        print("Memory Usage:", metadata["memory_mb"], "MB")

        if is_python:
            print("\nPython process identified successfully!")
            print("Target process is ready for profiling integration.")
        else:
            print("\nSelected process is not identified as Python.")

        return metadata

    except psutil.ZombieProcess:
        print("Error: Process is no longer active.")

    except psutil.NoSuchProcess:
        print("Error: Process ID does not exist.")

    except psutil.AccessDenied:
        print("Error: Access denied to this process.")

    return None


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="TachyonPulse PID Attachment CLI"
    )

    parser.add_argument(
        "pid",
        type=int,
        help="Process ID of the target application"
    )

    args = parser.parse_args()

    result = attach_to_process(args.pid)

    if result:
        print("\nAttachment metadata collected successfully.")
