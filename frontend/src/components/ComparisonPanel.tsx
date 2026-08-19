import { Bar, BarChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { useApp } from "../hooks/useApp";

export function ComparisonPanel() {
  const { comparison, suppliers } = useApp();
  const rows =
    comparison?.ranked_suppliers.map((row) => ({
      name: suppliers.find((supplier) => supplier.supplier_id === row.supplier_id)?.name ?? row.supplier_id,
      score: Math.round(row.overall_score * 100),
    })) ?? [];

  return (
    <section className="glass-panel rounded-[2rem] p-5">
      <h2 className="text-lg font-semibold text-slate-950 dark:text-white">Interactive Comparison Preview</h2>
      <div className="mt-3 h-56">
        {rows.length ? (
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={rows} layout="vertical" margin={{ left: 20, right: 12 }}>
              <CartesianGrid strokeDasharray="3 3" horizontal={false} />
              <XAxis type="number" domain={[0, 100]} />
              <YAxis dataKey="name" type="category" width={130} tick={{ fontSize: 12 }} />
              <Tooltip />
              <Bar dataKey="score" fill="#7c3aed" radius={[0, 8, 8, 0]} />
            </BarChart>
          </ResponsiveContainer>
        ) : (
          <div className="grid h-full place-items-center rounded-2xl border border-dashed border-slate-200/70 text-sm text-slate-500 dark:border-white/10">
            No comparison available yet.
          </div>
        )}
      </div>
    </section>
  );
}
