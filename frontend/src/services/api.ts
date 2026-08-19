import type {
  AgentRun,
  AgentRunTrace,
  ApprovalRequest,
  ComparisonResult,
  MessageDraft,
  Project,
  RFQDraft,
  RunEvent,
  SupplierCandidate,
} from "../types/api";

function resolveApiBaseUrl(): string {
  if (import.meta.env.VITE_API_BASE_URL) {
    return import.meta.env.VITE_API_BASE_URL;
  }
  if (typeof window !== "undefined") {
    return `${window.location.protocol}//${window.location.hostname}:8000`;
  }
  return "http://localhost:8000";
}

const API_BASE_URL = resolveApiBaseUrl();

async function request<T>(path: string, options?: RequestInit): Promise<T> {
  try {
    const response = await fetch(`${API_BASE_URL}/api${path}`, {
      headers: options?.body instanceof FormData ? undefined : { "Content-Type": "application/json" },
      ...options,
    });
    if (!response.ok) {
      const detail = await response.text();
      throw new Error(detail || `Request failed: ${response.status}`);
    }
    return response.json() as Promise<T>;
  } catch (caught) {
    if (caught instanceof TypeError) {
      throw new Error(`Cannot reach backend at ${API_BASE_URL}. Start FastAPI on port 8000 and refresh.`);
    }
    throw caught;
  }
}

export const api = {
  health: () => request<{ status: string; integrations: Record<string, string> }>("/health"),
  projects: () => request<{ projects: Project[] }>("/projects"),
  suppliers: (projectId: string) =>
    request<{ suppliers: SupplierCandidate[] }>(`/projects/${projectId}/suppliers?max_moq=5000&min_rating=4`),
  startRun: (projectId: string, content: string) =>
    request<AgentRun>(`/projects/${projectId}/runs`, {
      method: "POST",
      body: JSON.stringify({
        project_id: projectId,
        input: {
          type: "text",
          content,
          idempotency_key: `artifact-${Date.now()}`,
        },
        mock_mode: true,
        idempotency_key: `run-${Date.now()}`,
      }),
    }),
  trace: (runId: string) => request<AgentRunTrace>(`/runs/${runId}/trace`),
  events: (runId: string) => request<RunEvent[]>(`/runs/${runId}/events/snapshot`),
  approvals: (runId?: string) =>
    request<ApprovalRequest[]>(`/approvals${runId ? `?run_id=${runId}` : ""}`),
  approve: (approval: ApprovalRequest) =>
    request<ApprovalRequest>(`/approvals/${approval.approval_id}/decision`, {
      method: "POST",
      body: JSON.stringify({
        approval_id: approval.approval_id,
        status: "approved",
        decided_by: "profile_demo",
        comment: "Approved from demo UI.",
        idempotency_key: `approval-${Date.now()}`,
      }),
    }),
  resumeRun: (runId: string) =>
    request<AgentRun>(`/runs/${runId}/resume`, {
      method: "POST",
    }),
  messages: (projectId: string) => request<MessageDraft[]>(`/messages/drafts?project_id=${projectId}`),
  upload: (projectId: string, file: File) => {
    const data = new FormData();
    data.append("file", file);
    return request(`/projects/${projectId}/uploads`, { method: "POST", body: data });
  },
  compare: (projectId: string, supplierIds: string[]) =>
    request<ComparisonResult>(`/projects/${projectId}/comparisons`, {
      method: "POST",
      body: JSON.stringify({
        project_id: projectId,
        supplier_ids: supplierIds,
        rubric: { rubric_id: "ui_default", weights: {} },
        idempotency_key: `comparison-${Date.now()}`,
      }),
    }),
  rfq: (rfqId: string) => request<RFQDraft>(`/rfqs/${rfqId}`),
};
