from fastapi import APIRouter, Depends

from backend.dependencies.permissions import require_roles
from database.models import User


router = APIRouter(
    prefix="/admin",
    tags=["Administration"]
)


@router.get("/dashboard")
def admin_dashboard(
    current_user: User = Depends(require_roles("admin"))
):
    return {
        "message": "Administrator access granted.",
        "administrator": current_user.full_name,
        "organization_id": str(current_user.organization_id),
        "role": current_user.role
    }