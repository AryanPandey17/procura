from app.repositories.memory import InMemoryRepository, make_citation, new_id
from app.schemas.common import EvidenceClaim, EvidenceLabel
from app.schemas.research import BusinessReport, OpportunityScore, ProductBrief, ResearchFinding


class ResearchService:
    def __init__(self, repository: InMemoryRepository) -> None:
        self.repository = repository

    async def product_research(self, project_id: str, query: str) -> list[ResearchFinding]:
        chunks = [chunk for chunk in self.repository.chunks.values() if chunk.project_id == project_id]
        citations = [make_citation(chunk) for chunk in chunks[:2]]
        finding = ResearchFinding(
            finding_id=new_id("finding"),
            topic=query,
            summary=EvidenceClaim(
                claim_id=new_id("claim"),
                text="Seeded evidence highlights leak resistance, durable coating, and fast logo proofing.",
                label=EvidenceLabel.RETRIEVED_FACT,
                citations=citations[:1],
                confidence=0.84,
            ),
            supporting_claims=[
                EvidenceClaim(
                    claim_id=new_id("claim"),
                    text="Fast logo proofing appears in the seeded buyer review summary.",
                    label=EvidenceLabel.RETRIEVED_FACT,
                    citations=citations[:1],
                    confidence=0.82,
                )
            ],
            risks=[
                EvidenceClaim(
                    claim_id=new_id("claim"),
                    text="Real demand, margin, and competitor pricing need live-source validation.",
                    label=EvidenceLabel.MISSING_EVIDENCE,
                    citations=[],
                    confidence=0.75,
                    missing_evidence_reason="Mock mode has no live market data provider configured.",
                )
            ],
            confidence=0.78,
        )
        self.repository.research_findings[finding.finding_id] = finding
        return [finding]

    async def opportunity_score(self, project_id: str) -> OpportunityScore:
        findings = list(self.repository.research_findings.values())
        rationale = findings[0].supporting_claims if findings else []
        return OpportunityScore(
            opportunity_id=new_id("opp"),
            market_score=0.72,
            margin_potential_score=0.62,
            risk_score=0.34,
            confidence=0.7,
            rationale=rationale,
        )

    async def product_brief(self, project_id: str) -> ProductBrief:
        findings = await self.product_research(project_id, "product redesign")
        summary = findings[0].summary
        missing = findings[0].risks
        return ProductBrief(
            brief_id=new_id("brief"),
            title="Improved insulated bottle brief",
            target_customer=summary,
            proposed_features=[summary],
            pain_points=findings[0].supporting_claims,
            differentiation=findings[0].supporting_claims,
            missing_evidence=missing,
        )

    async def business_report(self, project_id: str, prompt: str) -> BusinessReport:
        lower = prompt.lower()
        is_ai = "ai" in lower or "artificial intelligence" in lower
        idea = "AI business" if is_ai else "business"
        title = f"Practical launch plan for a new {idea}"

        missing_market = self._missing(
            (
                "Live market size, competitor pricing, local regulations, and customer willingness-to-pay are not "
                "available in mock mode."
            ),
            (
                "No live search provider, uploaded market research, or customer interview data was used for this "
                "local mock response."
            ),
        )
        missing_finance = self._missing(
            "Revenue projections and exact startup costs need real inputs before they should be used for decisions.",
            "The prompt did not include geography, budget, team capacity, sales channel, or pricing data.",
        )

        executive_summary = [
            self._inference(
                (
                    "Start with a narrow, paid problem instead of a broad AI idea: choose one customer segment, "
                    "one painful workflow, and one measurable outcome."
                ),
                0.82,
            ),
            self._inference(
                (
                    "The safest first product is a service-assisted offer that uses AI internally, then turns repeated "
                    "delivery steps into software after demand is proven."
                ),
                0.78,
            ),
        ]
        business_model = [
            self._inference(
                (
                    "Begin as a productized service or micro-SaaS: charge for a clear business result such as "
                    "qualified leads, saved hours, faster reporting, or lower support load."
                ),
                0.8,
            ),
            self._inference(
                (
                    "Use three tiers: setup fee for implementation, monthly retainer or subscription for ongoing use, "
                    "and optional performance-based upside where appropriate."
                ),
                0.72,
            ),
        ]
        target_customer = [
            self._inference(
                (
                    "Pick customers who already spend money on the workflow: agencies, clinics, real-estate teams, "
                    "ecommerce operators, recruiters, accountants, or local service businesses."
                ),
                0.76,
            ),
            self._inference(
                (
                    "Avoid selling generic AI automation first. Sell a named outcome to a named role, for example "
                    "'reduce support reply time for Shopify stores'."
                ),
                0.8,
            ),
        ]
        validation_steps = [
            self._inference(
                (
                    "Interview 15-20 target customers and capture exact pain, current workaround, budget owner, "
                    "and buying trigger."
                ),
                0.84,
            ),
            self._inference(
                "Create a one-page offer and ask for deposits or paid pilots before building a full product.",
                0.82,
            ),
            self._inference(
                "Deliver the first 3-5 pilots manually with AI tools, then document repeated steps for automation.",
                0.79,
            ),
        ]
        go_to_market_plan = [
            self._inference(
                (
                    "Build a list of 100 niche prospects and send highly specific outreach tied to their visible "
                    "workflow or business model."
                ),
                0.77,
            ),
            self._inference(
                (
                    "Publish proof-of-work content: before/after examples, teardown posts, ROI calculators, "
                    "and short demos."
                ),
                0.74,
            ),
            self._inference(
                (
                    "Use partnerships with agencies or consultants already serving the niche once the offer converts "
                    "directly."
                ),
                0.69,
            ),
        ]
        operations_plan = [
            self._inference(
                (
                    "Set up a lightweight CRM, customer interview database, proposal template, onboarding checklist, "
                    "delivery SOP, and weekly metrics review."
                ),
                0.8,
            ),
            self._inference(
                (
                    "Keep human review in any workflow that affects money, legal terms, private data, hiring, "
                    "regulated advice, or outbound messages."
                ),
                0.86,
            ),
        ]
        risks = [
            self._inference(
                (
                    "The main execution risk is building a clever AI product before proving that a specific customer "
                    "will pay for the outcome."
                ),
                0.84,
            ),
            self._inference(
                (
                    "Data privacy, model reliability, and unclear ROI can block business adoption unless handled "
                    "explicitly in the offer."
                ),
                0.78,
            ),
            missing_market,
        ]
        key_metrics = [
            self._inference(
                (
                    "Track interviews completed, response rate, pilot conversion, time saved per customer, gross "
                    "margin, churn signals, and payback period."
                ),
                0.8,
            ),
            self._inference(
                (
                    "Use one north-star metric connected to the buyer's pain, such as hours saved, qualified leads "
                    "generated, or ticket resolution time."
                ),
                0.77,
            ),
        ]
        next_actions = [
            self._inference(
                (
                    "Day 1-7: choose one niche, write a one-sentence offer, create the prospect list, and book "
                    "discovery calls."
                ),
                0.84,
            ),
            self._inference(
                (
                    "Day 8-30: sell 3 paid pilots, deliver manually, measure the before/after result, and collect "
                    "testimonials."
                ),
                0.82,
            ),
            self._inference(
                (
                    "Day 31-90: convert repeatable delivery into a simple app or workflow, formalize pricing, and "
                    "build one repeatable acquisition channel."
                ),
                0.78,
            ),
        ]

        return BusinessReport(
            report_id=new_id("business_report"),
            project_id=project_id,
            title=title,
            executive_summary=executive_summary,
            business_model=business_model,
            target_customer=target_customer,
            validation_steps=validation_steps,
            go_to_market_plan=go_to_market_plan,
            operations_plan=operations_plan,
            risks=risks,
            key_metrics=key_metrics,
            next_actions=next_actions,
            missing_evidence=[missing_market, missing_finance],
            confidence=0.74,
        )

    def _inference(self, text: str, confidence: float = 0.75) -> EvidenceClaim:
        return EvidenceClaim(
            claim_id=new_id("claim"),
            text=text,
            label=EvidenceLabel.AGENT_INFERENCE,
            citations=[],
            confidence=confidence,
        )

    def _missing(self, text: str, reason: str) -> EvidenceClaim:
        return EvidenceClaim(
            claim_id=new_id("claim"),
            text=text,
            label=EvidenceLabel.MISSING_EVIDENCE,
            citations=[],
            confidence=0.7,
            missing_evidence_reason=reason,
        )
