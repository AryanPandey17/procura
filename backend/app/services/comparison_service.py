from app.repositories.memory import InMemoryRepository, new_id
from app.schemas.common import EvidenceClaim, EvidenceLabel
from app.schemas.comparisons import ComparisonRequest, ComparisonResult, RankedSupplier


class ComparisonService:
    def __init__(self, repository: InMemoryRepository) -> None:
        self.repository = repository

    async def compare(self, request: ComparisonRequest) -> ComparisonResult:
        ranked: list[RankedSupplier] = []
        for supplier_id in request.supplier_ids:
            supplier = self.repository.suppliers[supplier_id]
            score = self.repository.supplier_scores.get(supplier_id)
            components = score.component_scores if score else {}
            weights = request.rubric.weights
            price_fit = (
                0.9
                if supplier.price_band and supplier.price_band.max is not None and supplier.price_band.max <= 5.0
                else 0.5
            )
            moq_fit = components.get("moq_fit", 0.5)
            lead_time_fit = components.get("lead_time_fit", 0.5)
            rating_quality = components.get("rating_quality", (supplier.rating or 0) / 5.0)
            evidence_quality = score.evidence_quality if score else 0.5
            risk_penalty = score.risk_score if score else 0.5
            component_scores = {
                "price_fit": price_fit,
                "moq_fit": moq_fit,
                "lead_time_fit": lead_time_fit,
                "shipping_fit": 0.6,
                "rating_quality": rating_quality,
                "certification_support": evidence_quality,
                "customization_fit": 0.9 if supplier.capabilities else 0.4,
                "evidence_quality": evidence_quality,
                "risk_penalty": risk_penalty,
            }
            overall = (
                weights.price_fit * component_scores["price_fit"]
                + weights.moq_fit * component_scores["moq_fit"]
                + weights.lead_time_fit * component_scores["lead_time_fit"]
                + weights.shipping_fit * component_scores["shipping_fit"]
                + weights.rating_quality * component_scores["rating_quality"]
                + weights.certification_support * component_scores["certification_support"]
                + weights.customization_fit * component_scores["customization_fit"]
                + weights.evidence_quality * component_scores["evidence_quality"]
                - weights.risk_penalty * component_scores["risk_penalty"]
            )
            ranked.append(
                RankedSupplier(
                    supplier_id=supplier_id,
                    rank=0,
                    overall_score=round(overall, 4),
                    component_scores=component_scores,
                    strengths=supplier.capabilities,
                    risks=[
                        EvidenceClaim(
                            claim_id=new_id("claim_risk"),
                            text="Missing certificate evidence reduces supplier confidence.",
                            label=EvidenceLabel.AGENT_INFERENCE,
                            citations=[],
                            confidence=0.8,
                        )
                    ],
                )
            )
        ranked.sort(key=lambda item: item.overall_score, reverse=True)
        for index, item in enumerate(ranked, start=1):
            item.rank = index
        result = ComparisonResult(
            comparison_id=new_id("comparison"),
            project_id=request.project_id,
            rubric=request.rubric,
            ranked_suppliers=ranked,
        )
        self.repository.comparisons[result.comparison_id] = result
        return result
