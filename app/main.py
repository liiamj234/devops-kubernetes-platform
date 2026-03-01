import os
from fastapi import FastAPI

app = FastAPI()

APP_ENV = os.getenv("APP_ENV", "development")
APP_SECRET = os.getenv("APP_SECRET", "not-set")

@app.get("/")
def read_root():
    return {
        "message": "DevOps Platform Stack running",
        "environment": APP_ENV,
        "secret_configured": APP_SECRET != "not-set"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}