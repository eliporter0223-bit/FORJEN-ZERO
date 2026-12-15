from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr, Field


# USER REGISTRATION
class UserRegistration(BaseModel):
    email: EmailStr
    full_name: str = Field(min_length=2, max_length=150)
    password: str = Field(min_length=12, max_length=128)

    model_config = ConfigDict(extra="forbid")


# USER RESPONSE
class UserResponse(BaseModel):
    id: UUID
    organization_id: UUID
    email: EmailStr
    full_name: str
    role: str
    is_active: bool

    model_config = ConfigDict(from_attributes=True)


# USER LOGIN
class UserLogin(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=128)

    model_config = ConfigDict(extra="forbid")


# TOKEN RESPONSE
class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


# ORGANIZATION REGISTRATION
class OrganizationRegistration(BaseModel):
    organization_name: str = Field(min_length=2, max_length=150)
    admin_email: EmailStr
    admin_full_name: str = Field(min_length=2, max_length=150)
    admin_password: str = Field(min_length=12, max_length=128)

    model_config = ConfigDict(extra="forbid")


# ORGANIZATION RESPONSE
class OrganizationResponse(BaseModel):
    id: UUID
    name: str

    model_config = ConfigDict(from_attributes=True)


# ORGANIZATION LOGIN
class OrganizationLogin(BaseModel):
    organization_id: UUID
    email: EmailStr
    password: str = Field(min_length=1, max_length=128)

    model_config = ConfigDict(extra="forbid")