
import threading
import time
import psutil

def worker_task(name):
    print(f"{name} started")
    time.sleep(3)
    print(f"{name} completed")

def monitor_threads():
    print("\nTachyonPulse Thread Monitor")
    print("=" * 45)

    print("Active Python Threads:", threading.active_count())

    print("\n--- PYTHON THREAD DETAILS ---")

    for thread in threading.enumerate():
        print("Thread Name:", thread.name)
        print("Thread ID:", thread.ident)
        print("Thread Active:", thread.is_alive())
        print("Daemon Thread:", thread.daemon)
        print("-" * 30)

    print("\n--- OPERATING SYSTEM THREAD DETAILS ---")

    process = psutil.Process()

    for thread in process.threads():
        print("OS Thread ID:", thread.id)
        print("User CPU Time:", round(thread.user_time, 4))
        print("System CPU Time:", round(thread.system_time, 4))
        print("-" * 30)

def main():
    print("Starting TachyonPulse Thread Monitoring")

    thread1 = threading.Thread(
        target=worker_task,
        args=("Worker-1",),
        name="Worker-1"
    )

    thread2 = threading.Thread(
        target=worker_task,
        args=("Worker-2",),
        name="Worker-2"
    )

    thread1.start()
    thread2.start()

    time.sleep(0.5)

    monitor_threads()

    thread1.join()
    thread2.join()

    print("\nAll Worker Threads Completed")
    print("Thread Monitoring Finished")

if __name__ == "__main__":
    main()
