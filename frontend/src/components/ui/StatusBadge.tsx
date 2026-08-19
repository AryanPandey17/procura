type Props = {
  status?: string;
};

export function StatusBadge({ status = "idle" }: Props) {
  const tone =
    status === "completed" || status === "done" || status === "approved"
      ? "border-emerald-400/40 bg-emerald-400/10 text-emerald-700 dark:text-emerald-300"
      : status.includes("approval") || status === "pending"
        ? "border-amber-400/40 bg-amber-400/10 text-amber-700 dark:text-amber-300"
        : status === "failed" || status === "error"
          ? "border-rose-400/40 bg-rose-400/10 text-rose-700 dark:text-rose-300"
          : "border-indigo-400/40 bg-indigo-400/10 text-indigo-700 dark:text-indigo-300";

  return (
    <span className={["inline-flex items-center rounded-full border px-2.5 py-1 text-xs font-medium", tone].join(" ")}>
      {status.replaceAll("_", " ")}
    </span>
  );
}
