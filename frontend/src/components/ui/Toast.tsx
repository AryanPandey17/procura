import { AlertCircle } from "lucide-react";

export function Toast({ message }: { message?: string }) {
  if (!message) return null;
  return (
    <div className="fixed right-4 top-20 z-50 flex max-w-sm items-start gap-3 rounded-2xl border border-rose-400/30 bg-rose-50/95 p-4 text-sm text-rose-800 shadow-2xl backdrop-blur dark:bg-rose-950/90 dark:text-rose-100">
      <AlertCircle size={18} />
      <span>{message}</span>
    </div>
  );
}
