import { Search } from "lucide-react";

export function CommandPalette() {
  return (
    <label className="relative hidden w-full max-w-lg md:block">
      <Search className="absolute left-4 top-1/2 -translate-y-1/2 text-slate-400" size={17} />
      <input
        className="h-11 w-full rounded-2xl border border-slate-200/70 bg-white/70 pl-11 pr-4 text-sm text-slate-900 outline-none backdrop-blur placeholder:text-slate-400 focus:border-violet-400 dark:border-white/10 dark:bg-white/10 dark:text-white"
        placeholder="Search projects, plans, suppliers, RFQs or agents"
      />
    </label>
  );
}
