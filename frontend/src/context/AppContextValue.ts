import { createContext } from "react";
import type {
  AgentRun,
  AgentRunTrace,
  ApprovalRequest,
  ComparisonResult,
  MessageDraft,
  Project,
  SupplierCandidate,
} from "../types/api";

export type AppState = {
  loading: boolean;
  error?: string;
  project?: Project;
  run?: AgentRun;
  trace?: AgentRunTrace;
  suppliers: SupplierCandidate[];
  comparison?: ComparisonResult;
  approvals: ApprovalRequest[];
  messages: MessageDraft[];
  initialize: () => Promise<void>;
  startRun: (content: string) => Promise<void>;
  approveAndResume: (approval: ApprovalRequest) => Promise<void>;
  upload: (file: File) => Promise<void>;
};

export const AppContext = createContext<AppState | null>(null);
