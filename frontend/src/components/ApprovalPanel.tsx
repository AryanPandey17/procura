import { CheckCircle2, ShieldAlert } from "lucide-react";
import { useApp } from "../hooks/useApp";

export function ApprovalPanel() {
  const { approvals, approveAndResume, loading } = useApp();
  const pending = approvals.filter((approval) => approval.status === "pending");

  return (
    <section className="glass-panel rounded-[2rem] p-5">
      <div className="flex items-center justify-between">
        <div>
          <h2 className="text-lg font-semibold text-slate-950 dark:text-white">Human Approval</h2>
          <p className="text-sm text-slate-500 dark:text-slate-400">External actions stay blocked until approved.</p>
        </div>
        <ShieldAlert size={18} className="text-slate-500" />
      </div>
      <div className="mt-3 space-y-2">
        {approvals.length === 0 ? (
          <div className="rounded-2xl border border-dashed border-slate-200/70 p-4 text-sm text-slate-500 dark:border-white/10">
            No approval checkpoints yet.
          </div>
        ) : (
          approvals.map((approval) => (
            <div key={approval.approval_id} className="rounded-2xl border border-slate-200/70 bg-white/60 p-3 dark:border-white/10 dark:bg-white/5">
              <div className="flex items-start justify-between gap-3">
                <div>
                  <div className="text-sm font-medium text-slate-950 dark:text-white">{approval.summary}</div>
                  <div className="mt-1 text-xs text-slate-500 dark:text-slate-400">
                    {approval.action_type} · {approval.status}
                  </div>
                </div>
                {approval.status === "approved" ? <CheckCircle2 size={17} className="text-emerald-600" /> : null}
              </div>
              {approval.status === "pending" ? (
                <button
                  onClick={() => void approveAndResume(approval)}
                  disabled={loading}
                  className="mt-3 rounded-2xl bg-gradient-to-r from-emerald-600 to-blue-600 px-4 py-2 text-sm font-semibold text-white disabled:opacity-50"
                >
                  Approve and resume
                </button>
              ) : null}
            </div>
          ))
        )}
        {pending.length > 0 ? (
          <div className="text-xs text-slate-500">
            Approval resumes the graph and sends only the mock supplier message associated with this payload.
          </div>
        ) : null}
      </div>
    </section>
  );
}
