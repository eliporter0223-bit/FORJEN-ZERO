import json
import urllib.request
import urllib.error
from uuid import uuid4

from database.session import SessionLocal
from database.models import User
from security.passwords import hash_password
from security.tokens import create_access_token


API_URL = "http://127.0.0.1:8000/api/v1/admin/dashboard"

# Replace this with your administrator email.
ADMIN_EMAIL = "eliporter0223@gmail.com"


def test_member_permissions():

    db = SessionLocal()
    member = None

    try:
        # Find the real administrator account
        admin = db.query(User).filter(
            User.email == ADMIN_EMAIL,
            User.role == "admin"
        ).first()

        if admin is None:
            raise ValueError("Administrator account not found.")

        # Create a temporary member
        member = User(
            organization_id=admin.organization_id,
            email=f"member-{uuid4()}@example.com",
            full_name="Temporary Test Member",
            password_hash=hash_password(uuid4().hex),
            role="member",
            is_active=True
        )

        db.add(member)
        db.commit()
        db.refresh(member)

        member_id = member.id

        print("\nTemporary member created successfully.")
        print("Role:", member.role)

        # Generate an authentication token
        token = create_access_token(
            subject=str(member.id),
            token_version=member.token_version
        )

        # Attempt to access the administrator dashboard
        request = urllib.request.Request(
            API_URL,
            headers={
                "Authorization": f"Bearer {token}"
            }
        )

        try:
            with urllib.request.urlopen(request) as response:

                print("Unexpected HTTP Status:", response.status)

                raise AssertionError(
                    "SECURITY FAILURE: Member accessed administrator dashboard."
                )

        except urllib.error.HTTPError as error:

            result = json.loads(error.read().decode())

            print("HTTP Status:", error.code)
            print("Response:", result)

            assert error.code == 403

            print("\nMember access correctly rejected!")
            print("FORJEN ZERO RBAC test PASSED!")

    finally:

        if member is not None:

            db.rollback()

            temporary_member = db.get(User, member_id)

            if temporary_member is not None:
                db.delete(temporary_member)
                db.commit()

                print("\nTemporary member removed.")

        db.close()


if __name__ == "__main__":
    test_member_permissions()