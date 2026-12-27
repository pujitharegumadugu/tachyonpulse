
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import psutil
import time

app = FastAPI(title="TachyonPulse Dashboard API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "project": "TachyonPulse",
        "status": "Dashboard API Running"
    }

@app.get("/metrics")
def get_metrics():
    return {
        "cpu_usage": psutil.cpu_percent(interval=0.2),
        "memory_usage": psutil.virtual_memory().percent,
        "active_threads": psutil.Process().num_threads(),
        "timestamp": time.time()
    }
