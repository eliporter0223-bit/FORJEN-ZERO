from fastapi import APIRouter
from backend.routes import health

# Main API router for version 1
router = APIRouter(prefix="/api/v1")

# Register version 1 endpoints
router.include_router(health.router)