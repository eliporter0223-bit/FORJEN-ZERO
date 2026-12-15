from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from database.models import User
from security.passwords import hash_password
from backend.schemas.auth import UserRegistration

from security.passwords import verify_password
from backend.schemas.auth import UserLogin


def register_user(
    db: Session,
    organization_id: UUID,
    user_data: UserRegistration
) -> User:

    existing_user = db.scalar(
        select(User).where(
            User.organization_id == organization_id,
            User.email == str(user_data.email)
        )
    )

    if existing_user:
        raise ValueError("An account with this email already exists.")

    new_user = User(
        organization_id=organization_id,
        email=str(user_data.email),
        full_name=user_data.full_name,
        password_hash=hash_password(user_data.password),
        role="member",
        is_active=True
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

def authenticate_user(
    db: Session,
    organization_id: UUID,
    user_data: UserLogin
) -> User | None:

    user = db.scalar(
        select(User).where(
            User.organization_id == organization_id,
            User.email == str(user_data.email)
        )
    )

    if user is None:
        return None

    if not user.is_active:
        return None

    if not user.password_hash:
        return None

    if not verify_password(
        user_data.password,
        user.password_hash
    ):
        return None

    return user