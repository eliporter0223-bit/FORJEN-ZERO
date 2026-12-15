import hmac

from fastapi import APIRouter, Depends, Header, HTTPException, status
from sqlalchemy.orm import Session

from backend.config import settings
from backend.dependencies.auth import get_db
from backend.schemas.auth import (
    OrganizationRegistration,
    OrganizationResponse,
    UserResponse
)
from backend.services.organizations import create_organization


router = APIRouter(prefix="/organizations", tags=["Organizations"])


@router.post(
    "/bootstrap",
    status_code=status.HTTP_201_CREATED
)
def bootstrap_organization(
    registration: OrganizationRegistration,
    bootstrap_secret: str | None = Header(
        default=None,
        alias="X-Bootstrap-Secret"
    ),
    db: Session = Depends(get_db)
):
    if not settings.BOOTSTRAP_SECRET:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Organization onboarding is not configured."
        )

    if (
        bootstrap_secret is None
        or not hmac.compare_digest(
            bootstrap_secret,
            settings.BOOTSTRAP_SECRET
        )
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid onboarding credentials."
        )

    try:
        organization, admin = create_organization(db, registration)

        return {
            "message": "Organization created successfully.",
            "organization": OrganizationResponse.model_validate(organization),
            "administrator": UserResponse.model_validate(admin)
        }

    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc)
        )

    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Organization creation failed."
        )