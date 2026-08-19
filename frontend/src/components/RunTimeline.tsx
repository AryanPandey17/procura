import { AlertCircle, CheckCircle2, CircleDot, Clock } from "lucide-react";
import { useApp } from "../hooks/useApp";

function EventIcon({ type }: { type: string }) {
  if (type.includes("failed")) return <AlertCircle size={15} />;
  if (type.includes("completed")) return <CheckCircle2 size={15} />;
  if (type.includes("approval")) return <Clock size={15} />;
  return <CircleDot size={15} />;
}

export function RunTimeline() {
  const { trace } = useApp();
  const events = trace?.events ?? [];

  return (
    <section className="glass-panel rounded-[2rem] p-5">
      <h2 className="text-lg font-semibold text-slate-950 dark:text-white">Live LangGraph timeline</h2>
      <div className="mt-3 max-h-[420px] space-y-2 overflow-auto">
        {events.length === 0 ? (
          <div className="rounded-2xl border border-dashed border-slate-200/70 p-4 text-sm text-slate-500 dark:border-white/10">
            Start a workflow to stream graph progress.
          </div>
        ) : (
          events.map((event) => (
            <div key={event.event_id} className="flex gap-3 rounded-2xl border border-slate-200/70 bg-white/60 p-3 dark:border-white/10 dark:bg-white/5">
              <div className="mt-0.5 text-violet-500">
                <EventIcon type={event.type} />
              </div>
              <div className="min-w-0">
                <div className="text-xs font-semibold text-slate-950 dark:text-white">{event.type.replaceAll("_", " ")}</div>
                <div className="text-xs text-slate-500 dark:text-slate-400">
                  {event.agent ?? "system"} · {event.node ?? "run"}
                </div>
                {event.message ? <div className="mt-1 text-sm text-slate-700 dark:text-slate-300">{event.message}</div> : null}
              </div>
            </div>
          ))
        )}
      </div>
    </section>
  );
}
