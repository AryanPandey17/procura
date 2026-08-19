from pydantic import BaseModel


class Profile(BaseModel):
    profile_id: str
    tenant_id: str
    email: str
    role: str


class ProfileResponse(BaseModel):
    profile: Profile
