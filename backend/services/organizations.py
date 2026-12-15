from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database.models import Organization, User, SystemBootstrap
from backend.schemas.auth import OrganizationRegistration
from security.passwords import hash_password


def create_organization(
    db: Session,
    registration: OrganizationRegistration
) -> tuple[Organization, User]:

    try:
        # Check whether initial provisioning already happened
        existing_bootstrap = db.get(SystemBootstrap, 1)

        if existing_bootstrap is not None:
            raise ValueError("Initial organization setup is already complete.")

        # Create the organization
        organization = Organization(
            name=registration.organization_name
        )

        db.add(organization)
        db.flush()

        # Create the first administrator
        admin = User(
            organization_id=organization.id,
            email=str(registration.admin_email),
            full_name=registration.admin_full_name,
            password_hash=hash_password(registration.admin_password),
            role="admin",
            is_active=True
        )

        db.add(admin)

        # Record successful initial provisioning
        bootstrap_record = SystemBootstrap(id=1)
        db.add(bootstrap_record)

        # Commit all three records together
        db.commit()

        db.refresh(organization)
        db.refresh(admin)

        return organization, admin

    except IntegrityError as exc:
        db.rollback()
        raise ValueError(
            "Initial organization setup has already been completed."
        ) from exc

    except Exception:
        db.rollback()
        raise