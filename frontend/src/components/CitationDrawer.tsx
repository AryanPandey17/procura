import { BookOpen } from "lucide-react";
import { useApp } from "../hooks/useApp";

export function CitationDrawer() {
  const { suppliers } = useApp();
  const citations = suppliers.flatMap((supplier) =>
    supplier.citations.map((citation) => ({ ...citation, supplierName: supplier.name })),
  );

  return (
    <section className="glass-panel rounded-[2rem] p-5">
      <div className="flex items-center gap-2">
        <BookOpen size={17} />
        <h2 className="text-lg font-semibold text-slate-950 dark:text-white">RAG Source Chunks</h2>
      </div>
      <div className="mt-3 space-y-2">
        {citations.map((citation) => (
          <details key={citation.citation_id} className="rounded-2xl border border-slate-200/70 bg-white/60 p-3 dark:border-white/10 dark:bg-white/5">
            <summary className="cursor-pointer text-sm font-medium text-slate-950 dark:text-white">
              {citation.source_label} · {citation.supplierName}
            </summary>
            <p className="mt-2 text-sm leading-6 text-slate-700 dark:text-slate-300">{citation.excerpt}</p>
            <div className="mt-2 text-xs text-slate-500 dark:text-slate-400">
              {citation.doc_id} · {citation.chunk_id} · page {citation.page ?? "n/a"}
            </div>
          </details>
        ))}
      </div>
    </section>
  );
}
