from fastapi import APIRouter

# Create a router for health-related endpoints
router = APIRouter(tags=["Health"])


@router.get("/health")
def health_check():
    return {
        "status": "Healthy",
        "service": "FORJEN ZERO Backend",
        "version": "v1"
    }