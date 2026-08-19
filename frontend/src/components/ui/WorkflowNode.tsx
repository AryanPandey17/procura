import { CheckCircle2, CircleDot, Clock } from "lucide-react";

type Props = {
  label: string;
  detail: string;
  active?: boolean;
  done?: boolean;
};

export function WorkflowNode({ label, detail, active, done }: Props) {
  const Icon = done ? CheckCircle2 : active ? Clock : CircleDot;
  return (
    <div
      className={[
        "rounded-2xl border p-4 transition",
        active
          ? "border-violet-400 bg-violet-500/10 shadow-lg shadow-violet-500/20"
          : "border-slate-200/70 bg-white/70 dark:border-white/10 dark:bg-white/5",
      ].join(" ")}
    >
      <div className="flex items-center gap-2">
        <Icon size={16} className={active ? "text-violet-500" : "text-slate-400"} />
        <div className="text-sm font-semibold text-slate-950 dark:text-white">{label}</div>
      </div>
      <div className="mt-1 text-xs text-slate-500 dark:text-slate-400">{detail}</div>
    </div>
  );
}
