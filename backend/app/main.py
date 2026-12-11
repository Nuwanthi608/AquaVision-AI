from fastapi import FastAPI

app = FastAPI(
    title="AquaVision AI",
    description="AI-powered Water Surface Pollution Detection System",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to AquaVision AI",
        "status": "Backend is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }