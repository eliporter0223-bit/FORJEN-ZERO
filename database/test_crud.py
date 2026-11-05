from sqlalchemy import select

from database.session import SessionLocal
from database.models import (
    Organization,
    User,
    Device,
    SecurityEvent
)


def create_test_records():

    # Begin a database transaction
    with SessionLocal.begin() as session:

        # 1. Create or retrieve an organization
        organization = session.scalar(
            select(Organization).where(
                Organization.name == "FORJEN ZERO Test Organization"
            )
        )

        if organization is None:
            organization = Organization(
                name="FORJEN ZERO Test Organization"
            )

            session.add(organization)
            session.flush()

            print("Organization created!")

        else:
            print("Organization already exists.")

        # 2. Create or retrieve a user
        user = session.scalar(
            select(User).where(
                User.organization_id == organization.id,
                User.email == "admin@FORJEN ZERO-test.com"
            )
        )

        if user is None:
            user = User(
                organization_id=organization.id,
                email="admin@FORJEN ZERO-test.com",
                full_name="FORJEN ZERO Administrator",
                role="admin"
            )

            session.add(user)
            print("User registered!")

        else:
            print("User already exists.")

        # 3. Create or retrieve a device
        device = session.scalar(
            select(Device).where(
                Device.organization_id == organization.id,
                Device.hostname == "FORJEN ZERO-TEST-PC"
            )
        )

        if device is None:
            device = Device(
                organization_id=organization.id,
                name="Test Computer",
                hostname="FORJEN ZERO-TEST-PC",
                platform="Windows 11",
                agent_version="0.1.0"
            )

            session.add(device)
            session.flush()

            print("Device registered!")

        else:
            print("Device already exists.")

        # 4. Create a test security event
        event = session.scalar(
            select(SecurityEvent).where(
                SecurityEvent.organization_id == organization.id,
                SecurityEvent.title == "FORJEN ZERO Test Event"
            )
        )

        if event is None:
            event = SecurityEvent(
                organization_id=organization.id,
                device_id=device.id,
                event_type="test_event",
                severity="low",
                title="FORJEN ZERO Test Event",
                description="Testing FORJEN ZERO database operations."
            )

            session.add(event)
            print("Security event recorded!")

        else:
            print("Security event already exists.")

    # The transaction automatically commits here.


def retrieve_test_records():

    # Open a database session
    with SessionLocal() as session:

        print("\n========== FORJEN ZERO DATABASE RECORDS ==========\n")

        organizations = session.scalars(
            select(Organization)
        ).all()

        for organization in organizations:
            print(f"Organization: {organization.name}")

        users = session.scalars(
            select(User)
        ).all()

        for user in users:
            print(f"User: {user.full_name} | {user.email}")

        devices = session.scalars(
            select(Device)
        ).all()

        for device in devices:
            print(f"Device: {device.hostname} | {device.platform}")

        events = session.scalars(
            select(SecurityEvent)
        ).all()

        for event in events:
            print(f"Security Event: {event.title} | Severity: {event.severity}")


if __name__ == "__main__":

    create_test_records()
    retrieve_test_records()