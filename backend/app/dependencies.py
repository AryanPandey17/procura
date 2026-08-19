from app.config import Settings, get_settings
from app.graphs.workflow import WorkflowRunner
from app.repositories.memory import InMemoryRepository, repository
from app.services.approval_service import ApprovalService
from app.services.auth_service import AuthService
from app.services.comparison_service import ComparisonService
from app.services.document_service import DocumentService
from app.services.message_service import MessageService
from app.services.project_service import ProjectService
from app.services.rag_service import RAGService
from app.services.requirement_service import RequirementService
from app.services.research_service import ResearchService
from app.services.rfq_service import RFQService
from app.services.run_service import RunService
from app.services.supplier_service import SupplierService


def get_repository() -> InMemoryRepository:
    return repository


def settings_dependency() -> Settings:
    return get_settings()


def auth_service() -> AuthService:
    return AuthService(get_repository())


def project_service() -> ProjectService:
    return ProjectService(get_repository())


def document_service() -> DocumentService:
    return DocumentService(get_repository())


def requirement_service() -> RequirementService:
    return RequirementService(get_repository())


def rag_service() -> RAGService:
    return RAGService(get_repository())


def research_service() -> ResearchService:
    return ResearchService(get_repository())


def supplier_service() -> SupplierService:
    return SupplierService(get_repository())


def comparison_service() -> ComparisonService:
    return ComparisonService(get_repository())


def rfq_service() -> RFQService:
    return RFQService(get_repository())


def approval_service() -> ApprovalService:
    return ApprovalService(get_repository())


def message_service() -> MessageService:
    return MessageService(get_repository(), approval_service())


def workflow_runner() -> WorkflowRunner:
    return WorkflowRunner(
        repository=get_repository(),
        document_service=document_service(),
        requirement_service=requirement_service(),
        rag_service=rag_service(),
        research_service=research_service(),
        supplier_service=supplier_service(),
        comparison_service=comparison_service(),
        rfq_service=rfq_service(),
        approval_service=approval_service(),
        message_service=message_service(),
    )


def run_service() -> RunService:
    return RunService(get_repository(), workflow_runner())
