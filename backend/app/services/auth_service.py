from app.repositories.memory import InMemoryRepository
from app.schemas.auth import Profile


class AuthService:
    def __init__(self, repository: InMemoryRepository) -> None:
        self.repository = repository

    async def current_profile(self) -> Profile:
        return self.repository.profiles["profile_demo"]
