from fastapi import FastAPI
import psutil
import platform
from datetime import datetime

app = FastAPI(
    title="TachyonPulse",
    description="System Performance Monitoring",
    version="1.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to TachyonPulse",
        "status": "Running"
    }

@app.get("/monitor")
def monitor():

    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()

    return {
        "cpu_usage": cpu,
        "memory_usage": memory.percent,
        "total_memory": round(memory.total / (1024 ** 3), 2),
        "available_memory": round(memory.available / (1024 ** 3), 2),
        "processor": platform.processor(),
        "timestamp": datetime.now().isoformat()
    }