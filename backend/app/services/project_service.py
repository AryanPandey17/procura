from app.repositories.memory import InMemoryRepository, new_id
from app.schemas.projects import Project, ProjectCreateRequest, ProjectListResponse


class ProjectService:
    def __init__(self, repository: InMemoryRepository) -> None:
        self.repository = repository

    async def list_projects(self) -> ProjectListResponse:
        return ProjectListResponse(projects=list(self.repository.projects.values()))

    async def create_project(self, request: ProjectCreateRequest, profile_id: str) -> Project:
        profile = self.repository.profiles[profile_id]
        project = Project(
            project_id=new_id("proj"),
            tenant_id=profile.tenant_id,
            name=request.name,
            description=request.description,
            created_by=profile.profile_id,
        )
        self.repository.projects[project.project_id] = project
        self.repository.audit_logs.append(
            {
                "action": "project.create",
                "target_id": project.project_id,
                "actor_id": profile_id,
                "idempotency_key": request.idempotency_key,
            }
        )
        return project

    async def get_project(self, project_id: str) -> Project | None:
        return self.repository.projects.get(project_id)
