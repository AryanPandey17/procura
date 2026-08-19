from fastapi import APIRouter, Depends

from app.config import Settings
from app.dependencies import settings_dependency
from app.schemas.common import HealthResponse

router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthResponse)
async def health(settings: Settings = Depends(settings_dependency)) -> HealthResponse:
    missing = settings.missing_required_config
    return HealthResponse(
        status="degraded" if missing else "ok",
        app_env=settings.app_env,
        mock_mode_available=True,
        missing_required_config=missing,
        integrations=settings.integration_status(),
    )
