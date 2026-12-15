import json
import urllib.request
import urllib.error
from uuid import uuid4

from database.session import SessionLocal
from database.models import Organization, User
from security.tokens import create_access_token


def test_protected_endpoint():
    db = SessionLocal()
    organization = None

    try:
        # Create a temporary organization
        organization = Organization(
            name=f"Authentication Test {uuid4()}"
        )

        db.add(organization)
        db.flush()

        # Create a temporary user
        user = User(
            organization_id=organization.id,
            email=f"test-{uuid4()}@example.com",
            full_name="Authentication Test User",
            role="member",
            is_active=True
        )

        db.add(user)
        db.commit()
        db.refresh(user)

        # Generate a JWT for the temporary user
        token = create_access_token(subject=str(user.id))

        # Send an authenticated request to the API
        request = urllib.request.Request(
            "http://127.0.0.1:8000/api/v1/auth/me",
            headers={
                "Authorization": f"Bearer {token}"
            }
        )

        with urllib.request.urlopen(request) as response:
            result = json.loads(response.read().decode())

            print("HTTP Status:", response.status)
            print("Authenticated User:", result["email"])
            print("User Role:", result["role"])

            assert response.status == 200
            assert result["id"] == str(user.id)
            assert result["email"] == user.email

            print("\nFORJEN ZERO authenticated access test PASSED!")

    finally:
        if organization is not None:
            db.rollback()
            db.delete(organization)
            db.commit()

        db.close()


if __name__ == "__main__":
    test_protected_endpoint()