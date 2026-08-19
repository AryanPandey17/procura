import type { AgentAvatarDefinition } from "../../constants/agentAvatars";

type Props = {
  agent: AgentAvatarDefinition;
  size?: "sm" | "md" | "lg";
  showMeta?: boolean;
};

const sizes = {
  sm: "h-10 w-10",
  md: "h-14 w-14",
  lg: "h-20 w-20",
};

export function AgentAvatar({ agent, size = "md", showMeta = true }: Props) {
  const Icon = agent.icon;
  return (
    <div className="flex min-w-0 items-center gap-3">
      <div
        className={[
          "relative grid shrink-0 place-items-center rounded-2xl bg-gradient-to-br text-white shadow-lg shadow-indigo-500/20",
          agent.gradient,
          sizes[size],
        ].join(" ")}
      >
        <Icon size={size === "lg" ? 30 : size === "md" ? 22 : 17} />
        <span className="absolute -right-1 -top-1 h-3 w-3 rounded-full border-2 border-white bg-cyan-300 dark:border-slate-950" />
      </div>
      {showMeta ? (
        <div className="min-w-0">
          <div className="truncate text-sm font-semibold text-slate-950 dark:text-white">{agent.name}</div>
          <div className="truncate text-xs text-slate-500 dark:text-slate-400">{agent.role}</div>
        </div>
      ) : null}
    </div>
  );
}
