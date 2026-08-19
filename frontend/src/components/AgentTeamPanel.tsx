import { agentAvatars } from "../constants/agentAvatars";
import { useApp } from "../hooks/useApp";
import { AgentAvatar } from "./ui/AgentAvatar";
import { StatusBadge } from "./ui/StatusBadge";

export function AgentTeamPanel() {
  const { trace } = useApp();
  const latestByAgent = new Map(trace?.events.map((event) => [event.agent, event]) ?? []);

  return (
    <section className="glass-panel rounded-[2rem] p-5">
      <div className="mb-3">
        <h2 className="text-lg font-semibold text-slate-950 dark:text-white">Agent Team</h2>
        <p className="text-sm text-slate-500 dark:text-slate-400">Live status is derived from run events.</p>
      </div>
      <div className="grid gap-3 sm:grid-cols-2 xl:grid-cols-3">
        {agentAvatars.slice(0, 12).map((agent, index) => {
          const backendName = Array.from(latestByAgent.keys())[index] ?? "";
          const event = latestByAgent.get(backendName);
          const status = event?.status ?? "idle";
          return (
            <div key={agent.key} className="rounded-2xl border border-slate-200/70 bg-white/60 p-3 dark:border-white/10 dark:bg-white/5">
              <AgentAvatar agent={agent} size="sm" />
              <div className="mt-3 flex items-center justify-between gap-2">
                <StatusBadge status={status} />
                <span className="truncate text-xs text-slate-500 dark:text-slate-400">{event?.node ?? "idle"}</span>
              </div>
            </div>
          );
        })}
      </div>
    </section>
  );
}
