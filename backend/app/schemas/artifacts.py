from datetime import datetime
from typing import Literal

from pydantic import BaseModel

from app.schemas.common import utc_now


class IngestInputRequest(BaseModel):
    type: Literal["text", "image", "url", "document"]
    content: str | None = None
    source_uri: str | None = None
    upload_id: str | None = None
    filename: str | None = None
    mime_type: str | None = None
    idempotency_key: str


class IngestedArtifact(BaseModel):
    artifact_id: str
    project_id: str
    type: Literal["text", "image", "url", "document"]
    source_uri: str | None = None
    storage_path: str | None = None
    checksum: str | None = None
    status: Literal["registered", "ingested", "failed"]
    created_at: datetime = utc_now()
