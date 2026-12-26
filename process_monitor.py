
import psutil

def monitor_processes():
    print("TachyonPulse Process Monitor")
    print("-" * 40)

    for process in psutil.process_iter(
        ["pid", "name", "status"]
    ):
        try:
            info = process.info

            print("PID:", info["pid"])
            print("Process Name:", info["name"])
            print("Status:", info["status"])
            print("-" * 40)

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

if __name__ == "__main__":
    monitor_processes()
