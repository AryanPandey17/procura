import { RunTimeline } from "../components/RunTimeline";
import { useApp } from "../hooks/useApp";

export function RunHistoryPage() {
  const { trace } = useApp();
  return (
    <div className="space-y-4">
      <section className="rounded-lg border border-slate-200 bg-white p-4">
        <h2 className="text-sm font-semibold">Run History</h2>
        <p className="mt-1 text-sm text-slate-600">
          Current trace contains {trace?.events.length ?? 0} events and {trace?.checkpoints.length ?? 0} checkpoints.
        </p>
      </section>
      <RunTimeline />
    </div>
  );
}
