from app.repositories.memory import InMemoryRepository, new_id
from app.schemas.common import EvidenceClaim, EvidenceLabel
from app.schemas.suppliers import (
    SupplierCandidate,
    SupplierListResponse,
    SupplierRiskScore,
    SupplierSearchFilters,
    VerificationResult,
)


class SupplierService:
    def __init__(self, repository: InMemoryRepository) -> None:
        self.repository = repository

    async def search(self, filters: SupplierSearchFilters) -> SupplierListResponse:
        suppliers = list(self.repository.suppliers.values())
        if filters.countries:
            suppliers = [item for item in suppliers if item.country in filters.countries]
        if filters.max_moq is not None:
            suppliers = [item for item in suppliers if item.min_moq and item.min_moq <= filters.max_moq]
        if filters.min_rating is not None:
            suppliers = [item for item in suppliers if item.rating and item.rating >= filters.min_rating]
        if filters.max_lead_time_days is not None:
            suppliers = [
                item for item in suppliers if item.lead_time_days and item.lead_time_days <= filters.max_lead_time_days
            ]
        return SupplierListResponse(suppliers=suppliers)

    async def verify_and_score(
        self, suppliers: list[SupplierCandidate]
    ) -> tuple[VerificationResult, list[SupplierRiskScore]]:
        checked = [claim for supplier in suppliers for claim in supplier.certifications + supplier.capabilities]
        unsupported = [claim for claim in checked if claim.label == EvidenceLabel.MISSING_EVIDENCE]
        grounded = [claim for claim in checked if claim.label == EvidenceLabel.RETRIEVED_FACT]
        groundedness = len(grounded) / max(len(checked), 1)
        result = VerificationResult(
            result_id=new_id("verification"),
            claims_checked=checked,
            unsupported_claims=unsupported,
            conflicts=[],
            groundedness_score=round(groundedness, 4),
            summary="Mock verifier checked supplier claims for citation support and missing evidence.",
        )
        scores = [self._score_supplier(supplier, unsupported) for supplier in suppliers]
        for score in scores:
            self.repository.supplier_scores[score.supplier_id] = score
        return result, scores

    def _score_supplier(
        self, supplier: SupplierCandidate, unsupported_claims: list[EvidenceClaim]
    ) -> SupplierRiskScore:
        missing_rate = len(unsupported_claims) / max(len(supplier.certifications) + len(supplier.capabilities), 1)
        evidence_quality = max(0.0, 1.0 - missing_rate)
        risk = min(1.0, 0.3 * missing_rate + 0.1)
        trust = max(0.0, (supplier.rating or 0) / 5.0 - risk * 0.2)
        capability = 0.85 if supplier.capabilities else 0.35
        rationale = [
            EvidenceClaim(
                claim_id=new_id("claim_score"),
                text="Supplier score uses visible components for trust, capability, risk, and evidence quality.",
                label=EvidenceLabel.AGENT_INFERENCE,
                citations=[],
                confidence=0.9,
            )
        ]
        return SupplierRiskScore(
            supplier_id=supplier.supplier_id,
            trust_score=round(trust, 4),
            capability_score=capability,
            risk_score=round(risk, 4),
            evidence_quality=round(evidence_quality, 4),
            component_scores={
                "missing_evidence_rate": round(missing_rate, 4),
                "rating_quality": round((supplier.rating or 0) / 5.0, 4),
                "lead_time_fit": 1.0 if supplier.lead_time_days and supplier.lead_time_days <= 30 else 0.5,
                "moq_fit": 1.0 if supplier.min_moq and supplier.min_moq <= 5000 else 0.4,
            },
            rationale=rationale,
        )
