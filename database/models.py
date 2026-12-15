from datetime import datetime, timezone
from uuid import UUID, uuid4
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

from sqlalchemy import (
    Boolean,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    UniqueConstraint,
    Uuid,
    func,
)


# Base class for all FORJEN ZERO database models
class Base(DeclarativeBase):
    pass

class Organization(Base):
    __tablename__ = "organizations"

    id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid4
    )

    name: Mapped[str] = mapped_column(
        String(200),
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )

    # Relationships
    users: Mapped[list["User"]] = relationship(
        back_populates="organization",
        cascade="all, delete-orphan"
    )

    devices: Mapped[list["Device"]] = relationship(
        back_populates="organization",
        cascade="all, delete-orphan"
    )

    security_events: Mapped[list["SecurityEvent"]] = relationship(
        back_populates="organization",
        cascade="all, delete-orphan"
    )

class User(Base):
    __tablename__ = "users"

    id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid4
    )

    organization_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("organizations.id", ondelete="CASCADE"),
        nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(320),
        nullable=False
    )

    password_hash: Mapped[str | None] = mapped_column(
    String(255),
    nullable=True
)

    full_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    role: Mapped[str] = mapped_column(
        String(50),
        default="member"
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True
    )
    
    token_version: Mapped[int] = mapped_column(
    Integer,
    default=0,
    server_default="0",
    nullable=False
)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )

    organization: Mapped["Organization"] = relationship(
        back_populates="users"
    )

    __table_args__ = (
        UniqueConstraint(
            "organization_id",
            "email",
            name="uq_user_organization_email"
        ),
    )

class Device(Base):
    __tablename__ = "devices"

    id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid4
    )

    organization_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("organizations.id", ondelete="CASCADE"),
        nullable=False
    )

    name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    hostname: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    platform: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    agent_version: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True
    )

    last_seen_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )

    organization: Mapped["Organization"] = relationship(
        back_populates="devices"
    )

    security_events: Mapped[list["SecurityEvent"]] = relationship(
        back_populates="device"
    )

class SecurityEvent(Base):
    __tablename__ = "security_events"

    id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid4
    )

    organization_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("organizations.id", ondelete="CASCADE"),
        nullable=False
    )

    device_id: Mapped[UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("devices.id", ondelete="SET NULL"),
        nullable=True
    )

    event_type: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    severity: Mapped[str] = mapped_column(
        String(30),
        default="low"
    )

    title: Mapped[str] = mapped_column(
        String(200),
        nullable=False
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    status: Mapped[str] = mapped_column(
        String(30),
        default="open"
    )

    occurred_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )

    organization: Mapped["Organization"] = relationship(
        back_populates="security_events"
    )

    device: Mapped["Device | None"] = relationship(
        back_populates="security_events"
    )

    __table_args__ = (
        Index("ix_security_events_organization", "organization_id"),
        Index("ix_security_events_severity", "severity"),
        Index("ix_security_events_occurred_at", "occurred_at"),
    )

class SystemBootstrap(Base):
    __tablename__ = "system_bootstrap"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    completed_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )