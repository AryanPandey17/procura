import { AlertTriangle, CheckCircle2, ClipboardList, Lightbulb, Rocket, ShieldCheck } from "lucide-react";
import { useApp } from "../hooks/useApp";
import type { BusinessReport, ClarificationDecision, EvidenceClaim } from "../types/api";
import { StatusBadge } from "./ui/StatusBadge";

function latestClarification(trace: ReturnType<typeof useApp>["trace"]): ClarificationDecision | undefined {
  const checkpoint = [...(trace?.checkpoints ?? [])].reverse().find((item) => item.clarification);
  if (checkpoint?.clarification) return checkpoint.clarification;
  const event = [...(trace?.events ?? [])].reverse().find((item) => item.payload?.clarification);
  return event?.payload?.clarification as ClarificationDecision | undefined;
}

function latestBusinessReport(trace: ReturnType<typeof useApp>["trace"]): BusinessReport | undefined {
  const checkpoint = [...(trace?.checkpoints ?? [])].reverse().find((item) => item.business_report);
  if (checkpoint?.business_report) return checkpoint.business_report;
  const event = [...(trace?.events ?? [])].reverse().find((item) => item.payload?.business_report);
  return event?.payload?.business_report as BusinessReport | undefined;
}

function claimList(claims: EvidenceClaim[], limit = 3) {
  return claims.slice(0, limit).map((claim) => (
    <li key={claim.claim_id} className="rounded-2xl bg-white/60 p-3 dark:bg-white/10">
      <div className="text-sm leading-6 text-slate-800 dark:text-slate-100">{claim.text}</div>
      <div className="mt-2 flex flex-wrap items-center gap-2">
        <StatusBadge status={claim.label} />
        <span className="text-xs text-slate-500 dark:text-slate-400">{Math.round(claim.confidence * 100)}% confidence</span>
      </div>
    </li>
  ));
}

export function RunOutputPanel() {
  const { run, trace, messages, approvals } = useApp();
  const clarification = latestClarification(trace);
  const businessReport = latestBusinessReport(trace);
  const latestMessage = messages[0];
  const pendingApproval = approvals.find((approval) => approval.status === "pending");

  if (!run) {
    return (
      <section className="glass-panel rounded-[2rem] p-5">
        <div className="flex items-start gap-3">
          <div className="grid h-11 w-11 place-items-center rounded-2xl bg-violet-500/10 text-violet-500">
            <Lightbulb size={20} />
          </div>
          <div>
            <h2 className="text-lg font-semibold text-slate-950 dark:text-white">Output will appear here</h2>
            <p className="mt-1 text-sm leading-6 text-slate-600 dark:text-slate-300">
              Try “How do I start an AI business?” or “Find suppliers for 5,000 custom bottles for gyms in the US.”
            </p>
          </div>
        </div>
      </section>
    );
  }

  if (businessReport) {
    return (
      <section className="glass-panel rounded-[2rem] p-5">
        <div className="flex items-start gap-3">
          <div className="grid h-11 w-11 place-items-center rounded-2xl bg-blue-500/10 text-blue-500">
            <Rocket size={20} />
          </div>
          <div className="min-w-0 flex-1">
            <div className="flex flex-wrap items-center gap-2">
              <h2 className="text-lg font-semibold text-slate-950 dark:text-white">{businessReport.title}</h2>
              <StatusBadge status="business plan ready" />
            </div>
            <p className="mt-2 text-sm leading-6 text-slate-600 dark:text-slate-300">
              This is a practical business strategy report generated in mock mode. It labels assumptions and missing
              evidence so you can act without pretending the app has live market proof.
            </p>
            <div className="mt-4 grid gap-3 xl:grid-cols-2">
              <div>
                <h3 className="mb-2 text-sm font-semibold text-slate-950 dark:text-white">Executive Summary</h3>
                <ul className="space-y-2">{claimList(businessReport.executive_summary)}</ul>
              </div>
              <div>
                <h3 className="mb-2 text-sm font-semibold text-slate-950 dark:text-white">Business Model</h3>
                <ul className="space-y-2">{claimList(businessReport.business_model)}</ul>
              </div>
              <div>
                <h3 className="mb-2 text-sm font-semibold text-slate-950 dark:text-white">Target Customer</h3>
                <ul className="space-y-2">{claimList(businessReport.target_customer)}</ul>
              </div>
              <div>
                <h3 className="mb-2 text-sm font-semibold text-slate-950 dark:text-white">Validation Steps</h3>
                <ul className="space-y-2">{claimList(businessReport.validation_steps)}</ul>
              </div>
              <div>
                <h3 className="mb-2 text-sm font-semibold text-slate-950 dark:text-white">Go-To-Market</h3>
                <ul className="space-y-2">{claimList(businessReport.go_to_market_plan)}</ul>
              </div>
              <div>
                <h3 className="mb-2 text-sm font-semibold text-slate-950 dark:text-white">Operations</h3>
                <ul className="space-y-2">{claimList(businessReport.operations_plan)}</ul>
              </div>
            </div>
            <div className="mt-4 grid gap-3 lg:grid-cols-3">
              <div className="rounded-2xl bg-blue-400/10 p-4">
                <div className="text-xs font-semibold uppercase tracking-[0.16em] text-blue-600 dark:text-blue-300">
                  Key Metrics
                </div>
                <ul className="mt-2 space-y-2">{claimList(businessReport.key_metrics, 2)}</ul>
              </div>
              <div className="rounded-2xl bg-amber-400/10 p-4">
                <div className="text-xs font-semibold uppercase tracking-[0.16em] text-amber-600 dark:text-amber-300">
                  Risks
                </div>
                <ul className="mt-2 space-y-2">{claimList(businessReport.risks, 2)}</ul>
              </div>
              <div className="rounded-2xl bg-violet-400/10 p-4">
                <div className="text-xs font-semibold uppercase tracking-[0.16em] text-violet-600 dark:text-violet-300">
                  Next Actions
                </div>
                <ul className="mt-2 space-y-2">{claimList(businessReport.next_actions, 3)}</ul>
              </div>
            </div>
          </div>
        </div>
      </section>
    );
  }

  if (clarification?.needs_clarification) {
    return (
      <section className="glass-panel rounded-[2rem] border-amber-300/40 p-5">
        <div className="flex items-start gap-3">
          <div className="grid h-11 w-11 place-items-center rounded-2xl bg-amber-400/10 text-amber-500">
            <AlertTriangle size={20} />
          </div>
          <div className="min-w-0 flex-1">
            <div className="flex flex-wrap items-center gap-2">
              <h2 className="text-lg font-semibold text-slate-950 dark:text-white">More sourcing details needed</h2>
              <StatusBadge status="clarification required" />
            </div>
            <p className="mt-2 text-sm leading-6 text-slate-600 dark:text-slate-300">
              This looks like a sourcing workflow, but it does not include enough sourcing constraints yet.
            </p>
            <div className="mt-4 grid gap-3 md:grid-cols-2">
              {clarification.questions.map((question) => (
                <div key={question.question_id} className="rounded-2xl bg-amber-400/10 p-4">
                  <div className="text-xs font-semibold uppercase tracking-[0.16em] text-amber-600 dark:text-amber-300">
                    {question.field_name}
                  </div>
                  <div className="mt-2 text-sm font-medium text-slate-950 dark:text-white">{question.question}</div>
                  <div className="mt-1 text-xs text-slate-500 dark:text-slate-400">{question.reason_required}</div>
                </div>
              ))}
            </div>
            <div className="mt-4 rounded-2xl bg-slate-950 p-4 text-sm leading-6 text-white">
              Example: Find suppliers for 1,000 AI-enabled desk lamps for US ecommerce, budget under ₹2,000 per unit,
              delivery in 45 days.
            </div>
          </div>
        </div>
      </section>
    );
  }

  if (run.status === "waiting_for_approval" || pendingApproval) {
    return (
      <section className="glass-panel rounded-[2rem] p-5">
        <div className="flex items-start gap-3">
          <div className="grid h-11 w-11 place-items-center rounded-2xl bg-violet-500/10 text-violet-500">
            <ShieldCheck size={20} />
          </div>
          <div className="min-w-0">
            <h2 className="text-lg font-semibold text-slate-950 dark:text-white">Workflow output is ready</h2>
            <p className="mt-1 text-sm leading-6 text-slate-600 dark:text-slate-300">
              Supplier shortlist, citations, comparison and RFQ draft were generated. The graph is paused before the
              supplier message can be sent.
            </p>
            {latestMessage ? (
              <div className="mt-4 rounded-2xl bg-white/60 p-4 text-sm dark:bg-white/10">
                <div className="font-semibold">{latestMessage.subject}</div>
                <div className="mt-1 text-slate-500 dark:text-slate-400">{latestMessage.status}</div>
              </div>
            ) : null}
          </div>
        </div>
      </section>
    );
  }

  if (run.status === "completed") {
    return (
      <section className="glass-panel rounded-[2rem] p-5">
        <div className="flex items-start gap-3">
          <div className="grid h-11 w-11 place-items-center rounded-2xl bg-emerald-400/10 text-emerald-500">
            <CheckCircle2 size={20} />
          </div>
          <div>
            <h2 className="text-lg font-semibold text-slate-950 dark:text-white">Workflow completed</h2>
            <p className="mt-1 text-sm leading-6 text-slate-600 dark:text-slate-300">
              The approved mock supplier message was sent and the run trace is available in Run History.
            </p>
          </div>
        </div>
      </section>
    );
  }

  return (
    <section className="glass-panel rounded-[2rem] p-5">
      <div className="flex items-center gap-3">
        <ClipboardList size={20} className="text-violet-500" />
        <div>
          <h2 className="text-lg font-semibold text-slate-950 dark:text-white">Workflow running</h2>
          <p className="text-sm text-slate-500 dark:text-slate-400">Current node: {run.current_node ?? "starting"}</p>
        </div>
      </div>
    </section>
  );
}
