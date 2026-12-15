from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from backend.dependencies.auth import get_db, get_current_user

from backend.schemas.auth import (
    OrganizationLogin,
    TokenResponse,
    UserLogin,
    UserResponse
)

from backend.services.auth import authenticate_user
from database.models import User
from security.tokens import create_access_token


router = APIRouter(prefix="/auth", tags=["Authentication"])


# GET AUTHENTICATED USER
@router.get("/me", response_model=UserResponse)
def get_authenticated_user(
    current_user: User = Depends(get_current_user)
):
    return current_user


# USER LOGIN
@router.post("/login", response_model=TokenResponse)
def login(
    login_data: OrganizationLogin,
    db: Session = Depends(get_db)
):
    credentials = UserLogin(
        email=login_data.email,
        password=login_data.password
    )

    user = authenticate_user(
        db=db,
        organization_id=login_data.organization_id,
        user_data=credentials
    )

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email, password, or organization.",
            headers={"WWW-Authenticate": "Bearer"}
        )

    access_token = create_access_token(
    subject=str(user.id),
    token_version=user.token_version
)

    return TokenResponse(
        access_token=access_token,
        token_type="bearer"
    )