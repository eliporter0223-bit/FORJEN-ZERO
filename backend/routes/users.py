from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.dependencies.auth import get_db
from backend.dependencies.permissions import require_roles
from backend.schemas.auth import UserRegistration, UserResponse
from backend.services.auth import register_user
from database.models import User


router = APIRouter(
    prefix="/users",
    tags=["User Management"]
)


# VIEW ORGANIZATION USERS
@router.get(
    "",
    response_model=list[UserResponse]
)
def list_organization_users(
    current_user: User = Depends(require_roles("admin")),
    db: Session = Depends(get_db)
):
    users = db.scalars(
        select(User).where(
            User.organization_id == current_user.organization_id
        ).order_by(User.created_at.desc())
    ).all()

    return users


# CREATE ORGANIZATION MEMBER
@router.post(
    "",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def create_organization_user(
    user_data: UserRegistration,
    current_user: User = Depends(require_roles("admin")),
    db: Session = Depends(get_db)
):
    try:
        new_user = register_user(
            db=db,
            organization_id=current_user.organization_id,
            user_data=user_data
        )

        return new_user

    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc)
        )