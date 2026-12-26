
import traceback
import time

def task_three():
    print("Task Three Started")
    time.sleep(1)
    print("\n--- RAW STACK TRACE ---")
    print("".join(traceback.format_stack()))

def task_two():
    print("Task Two Started")
    task_three()

def task_one():
    print("Task One Started")
    task_two()

if __name__ == "__main__":
    print("TachyonPulse Stack Trace Collector")
    task_one()
