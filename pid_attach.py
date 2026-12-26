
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
