import re
from typing import Literal

from app.repositories.memory import InMemoryRepository, new_id
from app.schemas.common import EvidenceClaim, EvidenceLabel
from app.schemas.requirements import ClarificationDecision, ClarificationQuestion, RequirementSet


class RequirementService:
    procurement_required_fields = ["category", "quantity", "destination"]
    procurement_keywords = {
        "supplier",
        "suppliers",
        "sourcing",
        "source",
        "rfq",
        "moq",
        "manufacturer",
        "factory",
        "vendor",
        "wholesale",
        "quote",
        "custom logo",
        "lead time",
        "certificate",
        "certification",
        "fob",
        "ship",
        "shipping",
    }

    def __init__(self, repository: InMemoryRepository) -> None:
        self.repository = repository

    async def extract(self, project_id: str, text: str) -> RequirementSet:
        lower = text.lower()
        if not self._is_procurement_prompt(lower):
            requirement = self._extract_general_business(project_id, text, lower)
            self.repository.requirements[requirement.requirement_id] = requirement
            return requirement

        requirement = self._extract_procurement(project_id, text, lower)
        self.repository.requirements[requirement.requirement_id] = requirement
        return requirement

    async def clarify(self, requirement: RequirementSet) -> ClarificationDecision:
        if requirement.workflow_domain == "general_business":
            return ClarificationDecision(
                needs_clarification=False,
                questions=[],
                rationale="General business prompts can proceed with labeled assumptions and missing evidence.",
            )

        questions = [
            ClarificationQuestion(
                question_id=new_id("question"),
                field_name=field,
                question=f"Please provide the required {field} for this sourcing request.",
                reason_required=f"{field} is required to run supplier discovery and RFQ generation.",
            )
            for field in requirement.required_missing_fields
        ]
        return ClarificationDecision(
            needs_clarification=bool(questions),
            questions=questions,
            rationale="Only required sourcing fields trigger clarification.",
        )

    def _extract_procurement(self, project_id: str, text: str, lower: str) -> RequirementSet:
        quantity_match = re.search(r"(\d[\d,]*)", text)
        category = self._claim(
            "category",
            "insulated stainless steel bottles" if "bottle" in lower else "custom procurement item",
            inferred="bottle" not in lower,
        )
        quantity = self._claim("quantity", quantity_match.group(1).replace(",", "")) if quantity_match else None
        destination = None
        if " us" in lower or "usa" in lower or "united states" in lower:
            destination = self._claim("destination", "United States")
        budget = None
        if "$" in text or "usd" in lower:
            budget = self._claim("budget", "Budget mentioned in user text; exact normalization pending")
        requirement = RequirementSet(
            requirement_id=new_id("req"),
            project_id=project_id,
            workflow_domain="procurement",
            business_stage="operations",
            desired_outcome=self._claim("desired_outcome", "Find and compare suitable suppliers", inferred=True),
            category=category,
            quantity=quantity,
            destination=destination,
            budget=budget,
            customization=[self._claim("customization", "Custom logo or branding")],
            required_missing_fields=[],
            optional_missing_fields=["certifications", "deadline", "target_moq", "materials"],
            status="validated",
        )
        missing = [
            field for field in self.procurement_required_fields if getattr(requirement, field, None) in (None, [], "")
        ]
        requirement.required_missing_fields = missing
        requirement.status = "needs_clarification" if missing else "validated"
        return requirement

    def _extract_general_business(self, project_id: str, text: str, lower: str) -> RequirementSet:
        idea = self._business_idea(lower)
        stage = self._business_stage(lower)
        category = self._claim("category", idea, inferred=True)
        outcome = self._claim("desired_outcome", self._desired_outcome(text), inferred=True)
        audience = self._claim("audience", "Target customer must be validated through interviews and demand tests")
        budget = self._claim("budget", "Budget is not specified")
        deadline = self._claim("deadline", "Timeline is not specified")
        return RequirementSet(
            requirement_id=new_id("req"),
            project_id=project_id,
            workflow_domain="general_business",
            business_stage=stage,
            desired_outcome=outcome,
            category=category,
            audience=audience,
            budget=budget,
            deadline=deadline,
            required_missing_fields=[],
            optional_missing_fields=["target_customer", "budget", "timeline", "geography", "current_assets"],
            status="validated",
        )

    def _is_procurement_prompt(self, lower: str) -> bool:
        return any(keyword in lower for keyword in self.procurement_keywords)

    def _business_idea(self, lower: str) -> str:
        if "ai" in lower or "artificial intelligence" in lower:
            return "AI-enabled business"
        if "ecommerce" in lower or "e-commerce" in lower:
            return "Ecommerce business"
        if "saas" in lower or "software" in lower:
            return "Software business"
        if "agency" in lower:
            return "Service agency business"
        return "Business idea"

    def _business_stage(self, lower: str) -> Literal["idea", "validation", "launch", "growth", "operations", "unknown"]:
        if "start" in lower or "new" in lower or "idea" in lower:
            return "idea"
        if "validate" in lower or "test" in lower:
            return "validation"
        if "launch" in lower:
            return "launch"
        if "grow" in lower or "scale" in lower or "marketing" in lower:
            return "growth"
        if "operate" in lower or "process" in lower or "sop" in lower:
            return "operations"
        return "unknown"

    def _desired_outcome(self, text: str) -> str:
        cleaned = text.strip().rstrip("?!.")
        return cleaned if cleaned else "Create a practical business plan"

    def _claim(self, name: str, text: str, *, inferred: bool = False) -> EvidenceClaim:
        return EvidenceClaim(
            claim_id=new_id(f"claim_{name}"),
            text=text,
            label=EvidenceLabel.AGENT_INFERENCE if inferred else EvidenceLabel.MISSING_EVIDENCE,
            citations=[],
            confidence=0.65 if inferred else 0.7,
            missing_evidence_reason=None if inferred else "User-provided text has not been chunk-cited yet.",
        )
