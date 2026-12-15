from fastapi import APIRouter

from backend.routes import health, auth, organizations, admin, users


router = APIRouter(prefix="/api/v1")

router.include_router(health.router)
router.include_router(auth.router)
router.include_router(organizations.router)
router.include_router(admin.router)
router.include_router(users.router)