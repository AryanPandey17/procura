from pydantic import BaseModel


class MockProviderStatus(BaseModel):
    llm: str = "deterministic_mock"
    web_search: str = "deterministic_mock"
    email: str = "mock_send_only_after_approval"
    embeddings: str = "local_token_overlap"
