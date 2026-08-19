import { MapPin, ShieldCheck, Star } from "lucide-react";
import type { SupplierCandidate } from "../../types/api";
import { StatusBadge } from "../ui/StatusBadge";

export function SupplierCard({ supplier }: { supplier: SupplierCandidate }) {
  return (
    <article className="glass-panel rounded-2xl p-5 transition hover:-translate-y-1 hover:shadow-2xl">
      <div className="flex items-start justify-between gap-4">
        <div>
          <h3 className="text-base font-semibold text-slate-950 dark:text-white">{supplier.name}</h3>
          <div className="mt-2 flex flex-wrap gap-2 text-xs text-slate-500 dark:text-slate-400">
            <span className="inline-flex items-center gap-1">
              <MapPin size={13} />
              {supplier.country ?? "Unknown"}
            </span>
            <span className="inline-flex items-center gap-1">
              <Star size={13} />
              {supplier.rating ?? "n/a"}
            </span>
          </div>
        </div>
        <StatusBadge status="verified" />
      </div>
      <div className="mt-4 grid grid-cols-3 gap-2 text-sm">
        <div className="rounded-2xl bg-slate-100 p-3 dark:bg-white/10">
          <div className="text-xs text-slate-500">MOQ</div>
          <div className="font-semibold">{supplier.min_moq?.toLocaleString() ?? "n/a"}</div>
        </div>
        <div className="rounded-2xl bg-slate-100 p-3 dark:bg-white/10">
          <div className="text-xs text-slate-500">Lead</div>
          <div className="font-semibold">{supplier.lead_time_days ?? "n/a"}d</div>
        </div>
        <div className="rounded-2xl bg-slate-100 p-3 dark:bg-white/10">
          <div className="text-xs text-slate-500">Evidence</div>
          <div className="flex items-center gap-1 font-semibold">
            <ShieldCheck size={14} />
            {supplier.citations.length}
          </div>
        </div>
      </div>
    </article>
  );
}
