
from fastapi import FastAPI
from datetime import datetime, timezone

# Initialize FinGuard AI application
app = FastAPI(
    title="FinGuard AI",
    description="AI-powered Financial Fraud Detection and Investigation System",
    version="0.1.0"
)


# Home API
@app.get("/")
def home():
    return {
        "message": "Welcome to FinGuard AI",
        "status": "Application is running"
    }


# Health Check API
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "project": "FinGuard AI",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
