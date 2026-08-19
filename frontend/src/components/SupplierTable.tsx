import { ExternalLink } from "lucide-react";
import { useApp } from "../hooks/useApp";

export function SupplierTable() {
  const { suppliers } = useApp();

  return (
    <section className="glass-panel rounded-[2rem] p-5">
      <h2 className="text-lg font-semibold text-slate-950 dark:text-white">Supplier Shortlist</h2>
      <div className="mt-3 overflow-x-auto">
        <table className="w-full min-w-[760px] border-collapse text-sm">
          <thead className="text-left text-xs uppercase tracking-[0.16em] text-slate-500 dark:text-slate-400">
            <tr className="border-b border-slate-200/70 dark:border-white/10">
              <th className="py-2">Supplier</th>
              <th>Country</th>
              <th>MOQ</th>
              <th>Price</th>
              <th>Lead time</th>
              <th>Evidence</th>
            </tr>
          </thead>
          <tbody>
            {suppliers.map((supplier) => (
              <tr key={supplier.supplier_id} className="border-b border-slate-100 dark:border-white/10">
                <td className="py-3 font-medium">{supplier.name}</td>
                <td>{supplier.country}</td>
                <td>{supplier.min_moq?.toLocaleString()}</td>
                <td>
                  {supplier.price_band
                    ? `${supplier.price_band.currency} ${supplier.price_band.min}–${supplier.price_band.max}`
                    : "Missing"}
                </td>
                <td>{supplier.lead_time_days} days</td>
                <td>
                  <span className="inline-flex items-center gap-1 rounded-full bg-violet-500/10 px-2 py-1 text-xs text-violet-700 dark:text-violet-200">
                    <ExternalLink size={13} />
                    {supplier.citations.length} chunks
                  </span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}
