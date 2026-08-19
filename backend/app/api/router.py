from fastapi import APIRouter

from app.api.routes import (
    approvals,
    auth,
    comparisons,
    documents,
    health,
    messages,
    projects,
    requirements,
    research,
    retrieval,
    rfqs,
    runs,
    suppliers,
)

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(auth.router)
api_router.include_router(projects.router)
api_router.include_router(requirements.router)
api_router.include_router(documents.router)
api_router.include_router(retrieval.router)
api_router.include_router(research.router)
api_router.include_router(suppliers.router)
api_router.include_router(comparisons.router)
api_router.include_router(rfqs.router)
api_router.include_router(approvals.router)
api_router.include_router(messages.router)
api_router.include_router(runs.router)
