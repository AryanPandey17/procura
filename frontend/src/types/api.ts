export type EvidenceLabel = "retrieved_fact" | "agent_inference" | "missing_evidence" | "conflict";

export type Citation = {
  citation_id: string;
  doc_id: string;
  chunk_id: string;
  source_label: string;
  source_uri?: string;
  page?: number;
  offset_start?: number;
  offset_end?: number;
  excerpt: string;
  retrieved_at: string;
};

export type EvidenceClaim = {
  claim_id: string;
  text: string;
  label: EvidenceLabel;
  citations: Citation[];
  confidence: number;
  missing_evidence_reason?: string;
  conflict_summary?: string;
};

export type Project = {
  project_id: string;
  name: string;
  description?: string;
};

export type AgentRun = {
  run_id: string;
  project_id: string;
  workflow_name?: "primary_business_workflow" | "primary_sourcing_workflow";
  status: "queued" | "running" | "waiting_for_approval" | "completed" | "failed";
  current_node?: string;
};

export type RunEvent = {
  event_id: string;
  run_id: string;
  project_id: string;
  timestamp: string;
  type: string;
  node?: string;
  agent?: string;
  status?: string;
  message?: string;
  payload?: Record<string, unknown>;
};

export type ClarificationQuestion = {
  question_id: string;
  field_name: string;
  question: string;
  reason_required: string;
  choices?: string[];
};

export type ClarificationDecision = {
  needs_clarification: boolean;
  questions: ClarificationQuestion[];
  rationale: string;
};

export type RunCheckpoint = {
  node: string;
  state_keys: string[];
  clarification?: ClarificationDecision;
  requirements?: Record<string, unknown>;
  business_report?: BusinessReport;
  recommendation_report?: Record<string, unknown>;
  rfq?: Record<string, unknown>;
  approval?: ApprovalRequest;
  message_draft?: MessageDraft;
  message_send_result?: Record<string, unknown>;
};

export type AgentRunTrace = {
  trace_id: string;
  run_id: string;
  events: RunEvent[];
  checkpoints: RunCheckpoint[];
};

export type PriceBand = {
  min?: number;
  max?: number;
  currency: string;
};

export type SupplierCandidate = {
  supplier_id: string;
  name: string;
  country?: string;
  rating?: number;
  min_moq?: number;
  price_band?: PriceBand;
  lead_time_days?: number;
  certifications: EvidenceClaim[];
  capabilities: EvidenceClaim[];
  citations: Citation[];
};

export type RankedSupplier = {
  supplier_id: string;
  rank: number;
  overall_score: number;
  component_scores: Record<string, number>;
  strengths: EvidenceClaim[];
  risks: EvidenceClaim[];
};

export type ComparisonResult = {
  comparison_id: string;
  project_id: string;
  ranked_suppliers: RankedSupplier[];
};

export type BusinessReport = {
  report_id: string;
  project_id: string;
  title: string;
  executive_summary: EvidenceClaim[];
  business_model: EvidenceClaim[];
  target_customer: EvidenceClaim[];
  validation_steps: EvidenceClaim[];
  go_to_market_plan: EvidenceClaim[];
  operations_plan: EvidenceClaim[];
  risks: EvidenceClaim[];
  key_metrics: EvidenceClaim[];
  next_actions: EvidenceClaim[];
  missing_evidence: EvidenceClaim[];
  confidence: number;
};

export type RFQDraft = {
  rfq_id: string;
  project_id: string;
  requirement_id: string;
  title: string;
  line_items: Array<{
    name: string;
    quantity: number;
    specifications: EvidenceClaim[];
    certifications_required: EvidenceClaim[];
  }>;
  destination?: string;
  deadline?: string;
  supplier_ids: string[];
  status: string;
};

export type ApprovalRequest = {
  approval_id: string;
  project_id: string;
  run_id?: string;
  action_type: string;
  summary: string;
  status: "pending" | "approved" | "rejected" | "changes_requested";
  payload: Record<string, unknown>;
};

export type MessageDraft = {
  message_id: string;
  project_id: string;
  supplier_id: string;
  rfq_id?: string;
  subject: string;
  body: string;
  citations: Citation[];
  status: "draft" | "pending_approval" | "approved_to_send" | "sent_mock" | "sent";
};
