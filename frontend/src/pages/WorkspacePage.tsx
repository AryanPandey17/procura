import { AgentTeamPanel } from "../components/AgentTeamPanel";
import { ApprovalPanel } from "../components/ApprovalPanel";
import { ApprovalModal } from "../components/ui/ApprovalModal";
import { ComparisonPanel } from "../components/ComparisonPanel";
import { MessagePanel } from "../components/MessagePanel";
import { RequirementIntake } from "../components/RequirementIntake";
import { RunTimeline } from "../components/RunTimeline";
import { RunOutputPanel } from "../components/RunOutputPanel";
import { SupplierTable } from "../components/SupplierTable";
import { WorkflowGraph } from "../components/WorkflowGraph";
import { SupplierCard } from "../components/cards/SupplierCard";
import { CitationDrawer } from "../components/CitationDrawer";
import { useApp } from "../hooks/useApp";

export function WorkspacePage() {
  const { approvals, approveAndResume, loading, suppliers } = useApp();
  const pendingApproval = approvals.find((approval) => approval.status === "pending");

  return (
    <div className="grid gap-5 xl:grid-cols-[minmax(0,1fr)_430px]">
      <ApprovalModal approval={pendingApproval} loading={loading} onApprove={(approval) => void approveAndResume(approval)} />
      <div className="space-y-4">
        <section className="relative overflow-hidden rounded-[2rem] bg-slate-950 p-6 text-white shadow-2xl shadow-indigo-950/30">
          <div className="absolute inset-0 grid-bg opacity-30" />
          <div className="absolute -right-24 -top-24 h-72 w-72 rounded-full bg-blue-500/30 blur-3xl" />
          <div className="relative">
            <div className="text-xs font-semibold uppercase tracking-[0.24em] text-cyan-200">Playground</div>
            <h1 className="mt-3 text-3xl font-semibold md:text-5xl">AI business command center</h1>
            <p className="mt-3 max-w-3xl text-sm leading-6 text-slate-300">
              Run agent workflows for startup strategy, product research, growth planning, operations, supplier
              sourcing and approval-safe business actions.
            </p>
          </div>
        </section>
        <RequirementIntake />
        <RunOutputPanel />
        <WorkflowGraph />
        <div className="grid gap-4 lg:grid-cols-2">
          {suppliers.map((supplier) => (
            <SupplierCard key={supplier.supplier_id} supplier={supplier} />
          ))}
        </div>
        <CitationDrawer />
        <SupplierTable />
        <ComparisonPanel />
      </div>
      <div className="space-y-4">
        <ApprovalPanel />
        <AgentTeamPanel />
        <RunTimeline />
        <MessagePanel />
      </div>
    </div>
  );
}
