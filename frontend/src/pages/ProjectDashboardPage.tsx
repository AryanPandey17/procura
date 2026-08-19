import { Activity, Bell, Database, FileText, PackageSearch } from "lucide-react";
import { ComparisonPanel } from "../components/ComparisonPanel";
import { SupplierTable } from "../components/SupplierTable";
import { MetricCard } from "../components/ui/MetricCard";
import { SkeletonLoader } from "../components/ui/SkeletonLoader";
import { useApp } from "../hooks/useApp";

export function ProjectDashboardPage() {
  const { project, run, suppliers, approvals, loading, messages } = useApp();

  return (
    <div className="space-y-5">
      <section className="relative overflow-hidden rounded-[2rem] bg-slate-950 p-6 text-white shadow-2xl shadow-indigo-950/30">
        <div className="absolute inset-0 grid-bg opacity-30" />
        <div className="relative flex flex-col justify-between gap-6 lg:flex-row lg:items-end">
          <div>
            <div className="text-xs font-semibold uppercase tracking-[0.24em] text-cyan-200">Dashboard</div>
            <h1 className="mt-3 text-3xl font-semibold md:text-5xl">{project?.name ?? "Business cockpit"}</h1>
            <p className="mt-3 max-w-2xl text-sm leading-6 text-slate-300">
              Monitor active strategy runs, business plans, supplier intelligence, approval checkpoints and RAG document
              readiness from one command surface.
            </p>
          </div>
          <div className="rounded-2xl border border-white/10 bg-white/10 p-4 text-sm backdrop-blur">
            Current run: {run?.status ?? "idle"}
          </div>
        </div>
      </section>
      <section className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
        <MetricCard label="Business assets" value={(messages.length + suppliers.length).toString()} detail="Plans and sourced options" icon={Database} />
        <MetricCard label="Approvals" value={approvals.length.toString()} detail="Human checkpoints" icon={Bell} />
        <MetricCard label="Drafts" value={messages.length.toString()} detail="Approval-gated messages" icon={FileText} />
        <MetricCard label="Agent run" value={run?.status ?? "Idle"} detail={run?.current_node ?? "No active node"} icon={Activity} />
      </section>
      {loading ? <SkeletonLoader rows={3} /> : null}
      <section className="grid gap-4 xl:grid-cols-[1fr_360px]">
        <SupplierTable />
        <div className="glass-panel rounded-[2rem] p-5">
          <div className="flex items-center gap-2">
            <PackageSearch size={18} className="text-violet-500" />
            <h2 className="text-lg font-semibold">Alerts and recommendations</h2>
          </div>
          <div className="mt-4 space-y-3 text-sm text-slate-600 dark:text-slate-300">
            <div className="rounded-2xl bg-amber-400/10 p-4">Live market evidence is missing until search or uploads are configured.</div>
            <div className="rounded-2xl bg-blue-400/10 p-4">Business prompts now produce strategy and next-action plans.</div>
            <div className="rounded-2xl bg-violet-400/10 p-4">Sourcing prompts still generate supplier and RFQ workflows.</div>
          </div>
        </div>
      </section>
      <ComparisonPanel />
    </div>
  );
}
