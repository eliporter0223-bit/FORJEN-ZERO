from fastapi import FastAPI
from backend.routes.api import v1

# Initialize FORJEN ZERO
app = FastAPI(
    title="FORJEN ZERO",
    description="AI-Powered Technology Intelligence Platform",
    version="0.1.0"
)

# Register API version 1
app.include_router(v1.router)


@app.get("/", tags=["General"])
def home():
    return {
        "application": "FORJEN ZERO",
        "status": "Online",
        "version": "0.1.0",
        "message": "Welcome to FORJEN ZERO!"
    }