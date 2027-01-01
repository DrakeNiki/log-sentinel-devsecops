from fastapi import FastAPI, Query

from app.config import settings
from app.schemas import LogEntry
from app.services.detector import analyze_log, anomalies_store

app = FastAPI(
    title="Log Sentinel API",
    description="Microservice for automated log analysis and anomaly detection",
    version="1.0.0"
)

@app.get("/")
async def root():
    return {
        "status": "online",
        "app_name": settings.app_name,
        "debug_mode": settings.debug_mode
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.post("/log")
async def receive_log(log_entry: LogEntry):
    result = analyze_log(log_entry)
    return {"status": "analyzed", **result}

@app.get("/anomalies")
async def get_anomalies(limit: int = Query(50, ge=1, le=500)):
    items = anomalies_store[-limit:]
    return {"count": len(anomalies_store), "returned": len(items), "items": items}