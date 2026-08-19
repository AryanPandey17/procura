from fastapi import APIRouter, Depends

from app.dependencies import auth_service
from app.schemas.auth import ProfileResponse
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["auth"])


@router.get("/profile", response_model=ProfileResponse)
async def get_profile(service: AuthService = Depends(auth_service)) -> ProfileResponse:
    return ProfileResponse(profile=await service.current_profile())
