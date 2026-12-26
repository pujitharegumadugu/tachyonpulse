
from fastapi import FastAPI
import time
import psutil

app = FastAPI(title="TachyonPulse Target Simulator")

@app.get("/")
def home():
    return {
        "project": "TachyonPulse",
        "application": "Target Workload Simulator",
        "status": "Running"
    }

@app.get("/health")
def health():
    return {
        "status": "Healthy",
        "timestamp": time.time()
    }

@app.get("/system")
def system():
    return {
        "cpu_usage": psutil.cpu_percent(interval=0.2),
        "memory_usage": psutil.virtual_memory().percent
    }
