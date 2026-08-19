from datetime import datetime

from pydantic import BaseModel

from app.schemas.common import utc_now


class ProjectCreateRequest(BaseModel):
    name: str
    description: str | None = None
    idempotency_key: str


class Project(BaseModel):
    project_id: str
    tenant_id: str
    name: str
    description: str | None = None
    created_by: str
    created_at: datetime = utc_now()
    updated_at: datetime = utc_now()


class ProjectListResponse(BaseModel):
    projects: list[Project]
