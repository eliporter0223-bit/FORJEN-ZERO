from uuid import uuid4

from sqlalchemy import select

from database.models import Organization, User
from database.session import SessionLocal
from security.passwords import verify_password
from backend.schemas.auth import UserRegistration
from backend.services.auth import register_user


def test_registration_service():

    db = SessionLocal()
    created_user = None

    try:
        # Find or create a test organization
        organization = db.scalar(
            select(Organization).where(
                Organization.name == "FORJEN ZERO Authentication Tests"
            )
        )

        if organization is None:
            organization = Organization(
                name="FORJEN ZERO Authentication Tests"
            )
            db.add(organization)
            db.commit()
            db.refresh(organization)

        # Generate a unique test email
        test_email = f"test-{uuid4().hex[:8]}@forjenzero.com"

        registration_data = UserRegistration(
            email=test_email,
            full_name="Authentication Test User",
            password="ForjenZero_Test123!"
        )

        # Register the user
        created_user = register_user(
            db,
            organization.id,
            registration_data
        )

        print("User registration: PASSED")

        # Verify password hashing
        assert created_user.password_hash != registration_data.password

        assert verify_password(
            registration_data.password,
            created_user.password_hash
        )

        print("Password hashing: PASSED")

        # Verify default role
        assert created_user.role == "member"

        print("Default member role: PASSED")

        # Test duplicate registration
        try:
            register_user(
                db,
                organization.id,
                registration_data
            )

            raise AssertionError("Duplicate registration was accepted.")

        except ValueError:
            print("Duplicate email rejection: PASSED")

        print("\nFORJEN ZERO registration service tests passed!")

    finally:
        # Remove the temporary test user
        if created_user is not None:
            db.delete(created_user)
            db.commit()

        db.close()


if __name__ == "__main__":
    test_registration_service()