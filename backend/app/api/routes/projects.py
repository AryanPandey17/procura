from fastapi import APIRouter, Depends, HTTPException, status

from app.dependencies import auth_service, project_service
from app.schemas.projects import Project, ProjectCreateRequest, ProjectListResponse
from app.services.auth_service import AuthService
from app.services.project_service import ProjectService

router = APIRouter(prefix="/projects", tags=["projects"])


@router.get("", response_model=ProjectListResponse)
async def list_projects(service: ProjectService = Depends(project_service)) -> ProjectListResponse:
    return await service.list_projects()


@router.post("", response_model=Project, status_code=status.HTTP_201_CREATED)
async def create_project(
    request: ProjectCreateRequest,
    projects: ProjectService = Depends(project_service),
    auth: AuthService = Depends(auth_service),
) -> Project:
    profile = await auth.current_profile()
    return await projects.create_project(request, profile.profile_id)


@router.get("/{project_id}", response_model=Project)
async def get_project(project_id: str, service: ProjectService = Depends(project_service)) -> Project:
    project = await service.get_project(project_id)
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
    return project
