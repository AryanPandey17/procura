import { Mail } from "lucide-react";
import { useApp } from "../hooks/useApp";

export function MessagePanel() {
  const { messages } = useApp();

  return (
    <section className="glass-panel rounded-[2rem] p-5">
      <div className="flex items-center gap-2">
        <Mail size={17} />
        <h2 className="text-lg font-semibold text-slate-950 dark:text-white">Supplier Communication</h2>
      </div>
      <div className="mt-3 space-y-3">
        {messages.length === 0 ? (
          <div className="rounded-2xl border border-dashed border-slate-200/70 p-4 text-sm text-slate-500 dark:border-white/10">
            Message drafts appear after RFQ creation.
          </div>
        ) : (
          messages.map((message) => (
            <article key={message.message_id} className="rounded-2xl border border-slate-200/70 bg-white/60 p-3 dark:border-white/10 dark:bg-white/5">
              <div className="flex items-center justify-between gap-2">
                <h3 className="text-sm font-semibold text-slate-950 dark:text-white">{message.subject}</h3>
                <span className="rounded-full bg-violet-500/10 px-2 py-1 text-xs text-violet-700 dark:text-violet-200">{message.status}</span>
              </div>
              <pre className="mt-3 whitespace-pre-wrap rounded-2xl bg-slate-100/80 p-3 text-xs leading-5 text-slate-700 dark:bg-white/10 dark:text-slate-300">
                {message.body}
              </pre>
            </article>
          ))
        )}
      </div>
    </section>
  );
}
