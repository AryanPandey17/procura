import hashlib
from typing import Literal

import fitz

from app.repositories.memory import InMemoryRepository, new_id
from app.schemas.artifacts import IngestedArtifact, IngestInputRequest
from app.schemas.retrieval import RetrievedChunk


class DocumentService:
    def __init__(self, repository: InMemoryRepository) -> None:
        self.repository = repository

    async def register_artifact(self, project_id: str, request: IngestInputRequest) -> IngestedArtifact:
        content = request.content or request.source_uri or request.upload_id or request.filename or ""
        checksum = hashlib.sha256(content.encode("utf-8")).hexdigest() if content else None
        artifact = IngestedArtifact(
            artifact_id=new_id("artifact"),
            project_id=project_id,
            type=request.type,
            source_uri=request.source_uri,
            storage_path=f"mock://storage/{request.upload_id}" if request.upload_id else None,
            checksum=checksum,
            status="ingested",
        )
        self.repository.artifacts[artifact.artifact_id] = artifact
        if request.content:
            await self.index_text(project_id, artifact.artifact_id, request.content)
        return artifact

    async def register_upload(
        self,
        project_id: str,
        filename: str,
        content_type: str | None,
        data: bytes,
    ) -> IngestedArtifact:
        checksum = hashlib.sha256(data).hexdigest()
        artifact_type: Literal["text", "image", "url", "document"] = (
            "document" if content_type == "application/pdf" else "text"
        )
        artifact = IngestedArtifact(
            artifact_id=new_id("artifact"),
            project_id=project_id,
            type=artifact_type,
            source_uri=None,
            storage_path=f"mock://storage/{filename}",
            checksum=checksum,
            status="ingested",
        )
        self.repository.artifacts[artifact.artifact_id] = artifact
        text = self._extract_pdf_text(data) if content_type == "application/pdf" else data.decode("utf-8")
        await self.index_text(project_id, artifact.artifact_id, text, doc_type=artifact_type)
        return artifact

    async def index_text(
        self,
        project_id: str,
        artifact_id: str,
        text: str,
        doc_type: str = "text",
    ) -> list[RetrievedChunk]:
        chunks: list[RetrievedChunk] = []
        size = 700
        overlap = 120
        start = 0
        page = 1
        while start < len(text):
            end = min(start + size, len(text))
            chunk_text = text[start:end]
            chunk = RetrievedChunk(
                doc_id=f"doc_{artifact_id}",
                chunk_id=new_id("chunk"),
                project_id=project_id,
                text=chunk_text,
                metadata={
                    "source_label": "User artifact",
                    "doc_type": doc_type,
                    "artifact_id": artifact_id,
                },
                page=page,
                offset_start=start,
                offset_end=end,
                similarity_score=0.0,
            )
            self.repository.chunks[chunk.chunk_id] = chunk
            chunks.append(chunk)
            if end == len(text):
                break
            start = max(end - overlap, start + 1)
            page += 1
        return chunks

    async def get_chunk(self, chunk_id: str) -> RetrievedChunk | None:
        return self.repository.chunks.get(chunk_id)

    def _extract_pdf_text(self, data: bytes) -> str:
        with fitz.open(stream=data, filetype="pdf") as document:
            pages = [page.get_text("text") for page in document]
        return "\n".join(pages).strip()
