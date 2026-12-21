import psutil

print("Welcome to TachyonPulse")

cpu = psutil.cpu_percent(interval=1)
memory = psutil.virtual_memory()

print("CPU Usage:", cpu, "%")
print("Memory Usage:", memory.percent, "%")