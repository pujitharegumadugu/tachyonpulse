
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import psutil
import time
import json
import os

app = FastAPI(title="TachyonPulse Dashboard API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "project": "TachyonPulse",
        "status": "Running"
    }

@app.get("/metrics")
def get_metrics():
    return {
        "cpu_usage": psutil.cpu_percent(interval=1),
        "memory_usage": psutil.virtual_memory().percent,
        "active_threads": psutil.Process().num_threads(),
        "timestamp": time.time()
    }

@app.get("/function-profile")
def get_function_profile():
    report_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "reports",
        "function_profile_report.json"
    )

    if not os.path.exists(report_path):
        return {"error": "Function profile report not found"}

    with open(report_path, "r", encoding="utf-8") as file:
        return json.load(file)

@app.get("/historical-metrics")
def get_historical_metrics():
    report_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "reports",
        "historical_metrics.json"
    )

    if not os.path.exists(report_path):
        return {"error": "Historical metrics report not found"}

    with open(report_path, "r", encoding="utf-8") as file:
        return json.load(file)
    
