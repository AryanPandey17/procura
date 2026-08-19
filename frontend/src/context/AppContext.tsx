import { useCallback, useMemo, useState, type ReactNode } from "react";
import { AppContext } from "./AppContextValue";
import { api } from "../services/api";
import type {
  AgentRun,
  AgentRunTrace,
  ApprovalRequest,
  ComparisonResult,
  MessageDraft,
  Project,
  SupplierCandidate,
} from "../types/api";

export function AppProvider({ children }: { children: ReactNode }) {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string>();
  const [project, setProject] = useState<Project>();
  const [run, setRun] = useState<AgentRun>();
  const [trace, setTrace] = useState<AgentRunTrace>();
  const [suppliers, setSuppliers] = useState<SupplierCandidate[]>([]);
  const [comparison, setComparison] = useState<ComparisonResult>();
  const [approvals, setApprovals] = useState<ApprovalRequest[]>([]);
  const [messages, setMessages] = useState<MessageDraft[]>([]);

  const refreshRun = useCallback(
    async (nextRun: AgentRun, nextProjectId: string) => {
      setRun(nextRun);
      const [nextTrace, nextApprovals, nextMessages, nextSuppliers] = await Promise.all([
        api.trace(nextRun.run_id),
        api.approvals(nextRun.run_id),
        api.messages(nextProjectId),
        api.suppliers(nextProjectId),
      ]);
      setTrace(nextTrace);
      setApprovals(nextApprovals);
      setMessages(nextMessages);
      setSuppliers(nextSuppliers.suppliers);
      if (nextSuppliers.suppliers.length) {
        setComparison(await api.compare(nextProjectId, nextSuppliers.suppliers.map((item) => item.supplier_id)));
      }
    },
    [],
  );

  const initialize = useCallback(async () => {
    setLoading(true);
    setError(undefined);
    try {
      const projects = await api.projects();
      const firstProject = projects.projects[0];
      setProject(firstProject);
      const supplierResponse = await api.suppliers(firstProject.project_id);
      setSuppliers(supplierResponse.suppliers);
      if (supplierResponse.suppliers.length) {
        setComparison(
          await api.compare(firstProject.project_id, supplierResponse.suppliers.map((item) => item.supplier_id)),
        );
      }
      setMessages(await api.messages(firstProject.project_id));
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Failed to initialize workspace");
    } finally {
      setLoading(false);
    }
  }, []);

  const startRun = useCallback(
    async (content: string) => {
      if (!project) return;
      setLoading(true);
      setError(undefined);
      try {
        const nextRun = await api.startRun(project.project_id, content);
        await refreshRun(nextRun, project.project_id);
      } catch (caught) {
        setError(caught instanceof Error ? caught.message : "Failed to start workflow");
      } finally {
        setLoading(false);
      }
    },
    [project, refreshRun],
  );

  const approveAndResume = useCallback(
    async (approval: ApprovalRequest) => {
      if (!project || !run) return;
      setLoading(true);
      setError(undefined);
      try {
        await api.approve(approval);
        const resumed = await api.resumeRun(run.run_id);
        await refreshRun(resumed, project.project_id);
      } catch (caught) {
        setError(caught instanceof Error ? caught.message : "Failed to approve and resume workflow");
      } finally {
        setLoading(false);
      }
    },
    [project, refreshRun, run],
  );

  const upload = useCallback(
    async (file: File) => {
      if (!project) return;
      setLoading(true);
      setError(undefined);
      try {
        await api.upload(project.project_id, file);
      } catch (caught) {
        setError(caught instanceof Error ? caught.message : "Failed to upload document");
      } finally {
        setLoading(false);
      }
    },
    [project],
  );

  const value = useMemo(
    () => ({
      loading,
      error,
      project,
      run,
      trace,
      suppliers,
      comparison,
      approvals,
      messages,
      initialize,
      startRun,
      approveAndResume,
      upload,
    }),
    [
      loading,
      error,
      project,
      run,
      trace,
      suppliers,
      comparison,
      approvals,
      messages,
      initialize,
      startRun,
      approveAndResume,
      upload,
    ],
  );

  return <AppContext.Provider value={value}>{children}</AppContext.Provider>;
}
