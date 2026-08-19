from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status

from app.dependencies import document_service
from app.schemas.artifacts import IngestedArtifact, IngestInputRequest
from app.schemas.retrieval import RetrievedChunk
from app.services.document_service import DocumentService

router = APIRouter(prefix="/projects/{project_id}", tags=["documents"])


@router.post("/artifacts", response_model=IngestedArtifact, status_code=status.HTTP_201_CREATED)
async def register_artifact(
    project_id: str,
    request: IngestInputRequest,
    service: DocumentService = Depends(document_service),
) -> IngestedArtifact:
    return await service.register_artifact(project_id, request)


@router.post("/uploads", response_model=IngestedArtifact, status_code=status.HTTP_201_CREATED)
async def upload_document(
    project_id: str,
    file: UploadFile = File(...),
    service: DocumentService = Depends(document_service),
) -> IngestedArtifact:
    data = await file.read()
    return await service.register_upload(project_id, file.filename or "upload", file.content_type, data)


@router.get("/chunks/{chunk_id}", response_model=RetrievedChunk)
async def get_chunk(
    project_id: str,
    chunk_id: str,
    service: DocumentService = Depends(document_service),
) -> RetrievedChunk:
    chunk = await service.get_chunk(chunk_id)
    if not chunk or chunk.project_id != project_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Chunk not found")
    return chunk
