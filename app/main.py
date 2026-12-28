from fastapi import FastAPI

app = FastAPI(
    title="Self-Healing Software Engineering Platform",
    description="An AI-powered platform to investigate software failures",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Self-Healing Platform",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }