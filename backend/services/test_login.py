from uuid import uuid4

from sqlalchemy import select

from backend.schemas.auth import UserLogin, UserRegistration
from backend.services.auth import authenticate_user, register_user
from database.models import Organization
from database.session import SessionLocal


def test_login():
    db = SessionLocal()
    organization = None
    user = None

    try:
        # Create an isolated test organization
        organization = Organization(
            name=f"FORJEN ZERO Login Test {uuid4().hex[:8]}"
        )

        db.add(organization)
        db.commit()
        db.refresh(organization)

        password = "ForjenZero_Test123!"

        # Register a temporary user
        user = register_user(
            db,
            organization.id,
            UserRegistration(
                email=f"login-{uuid4().hex[:8]}@example.com",
                full_name="Login Test User",
                password=password
            )
        )

        # Test successful login
        login_data = UserLogin(
            email=user.email,
            password=password
        )

        authenticated_user = authenticate_user(
            db,
            organization.id,
            login_data
        )

        assert authenticated_user is not None
        assert authenticated_user.id == user.id

        print("Successful login: PASSED")

        # Test incorrect password
        wrong_password = authenticate_user(
            db,
            organization.id,
            UserLogin(
                email=user.email,
                password="WrongPassword123!"
            )
        )

        assert wrong_password is None

        print("Incorrect password rejection: PASSED")

        # Test nonexistent account
        missing_user = authenticate_user(
            db,
            organization.id,
            UserLogin(
                email="missing@example.com",
                password=password
            )
        )

        assert missing_user is None

        print("Nonexistent account rejection: PASSED")

        # Test inactive account
        user.is_active = False
        db.commit()

        inactive_user = authenticate_user(
            db,
            organization.id,
            login_data
        )

        assert inactive_user is None

        print("Inactive account rejection: PASSED")

        # Restore active status for organization isolation test
        user.is_active = True
        db.commit()

        # Test organization isolation
        wrong_organization = authenticate_user(
            db,
            uuid4(),
            login_data
        )

        assert wrong_organization is None

        print("Organization isolation: PASSED")

        print("\nFORJEN ZERO login tests passed!")

    finally:
        # Remove temporary records
        if organization is not None:
            db.rollback()
            db.delete(organization)
            db.commit()

        db.close()


if __name__ == "__main__":
    test_login()