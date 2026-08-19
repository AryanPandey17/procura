import { useApp } from "../../hooks/useApp";

export function ComparisonTable() {
  const { comparison, suppliers } = useApp();
  const rows = comparison?.ranked_suppliers ?? [];
  return (
    <div className="overflow-hidden rounded-2xl border border-slate-200/70 bg-white/80 shadow-xl shadow-slate-200/40 backdrop-blur dark:border-white/10 dark:bg-white/5 dark:shadow-black/20">
      <div className="overflow-x-auto">
        <table className="w-full min-w-[760px] text-left text-sm">
          <thead className="bg-slate-100/80 text-xs uppercase tracking-[0.14em] text-slate-500 dark:bg-white/10 dark:text-slate-400">
            <tr>
              <th className="px-5 py-4">Rank</th>
              <th>Supplier</th>
              <th>Score</th>
              <th>MOQ fit</th>
              <th>Lead fit</th>
              <th>Evidence</th>
              <th>Risk</th>
            </tr>
          </thead>
          <tbody>
            {rows.map((row) => {
              const supplier = suppliers.find((item) => item.supplier_id === row.supplier_id);
              return (
                <tr key={row.supplier_id} className="border-t border-slate-200/70 dark:border-white/10">
                  <td className="px-5 py-4 font-semibold">#{row.rank}</td>
                  <td className="font-medium">{supplier?.name ?? row.supplier_id}</td>
                  <td>{Math.round(row.overall_score * 100)}</td>
                  <td>{Math.round((row.component_scores.moq_fit ?? 0) * 100)}%</td>
                  <td>{Math.round((row.component_scores.lead_time_fit ?? 0) * 100)}%</td>
                  <td>{Math.round((row.component_scores.evidence_quality ?? 0) * 100)}%</td>
                  <td>{Math.round((row.component_scores.risk_penalty ?? 0) * 100)}%</td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </div>
  );
}
