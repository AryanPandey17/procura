import { Image, Link2, Mic, Paperclip, Play, Upload } from "lucide-react";
import { useState } from "react";
import { useApp } from "../hooks/useApp";

const defaultPrompt =
  "How do I start a profitable AI business for small businesses?";

export function RequirementIntake() {
  const { startRun, upload, loading } = useApp();
  const [content, setContent] = useState(defaultPrompt);

  return (
    <section className="glass-panel rounded-[2rem] p-5">
      <div className="mb-4 flex items-center justify-between">
        <div>
          <h2 className="text-lg font-semibold text-slate-950 dark:text-white">Conversational business brief</h2>
          <p className="text-sm text-slate-500 dark:text-slate-400">
            Ask about strategy, growth, product, operations, sourcing, or upload evidence.
          </p>
        </div>
      </div>
      <div className="mb-3 flex flex-wrap gap-2">
        {[
          ["Text", Mic],
          ["Image", Image],
          ["File", Paperclip],
          ["URL", Link2],
        ].map(([label, Icon]) => {
          const Glyph = Icon as typeof Mic;
          return (
            <button
              key={label as string}
              className="inline-flex items-center gap-2 rounded-2xl border border-slate-200/70 bg-white/60 px-3 py-2 text-xs font-medium text-slate-600 dark:border-white/10 dark:bg-white/10 dark:text-slate-300"
            >
              <Glyph size={14} />
              {label as string}
            </button>
          );
        })}
      </div>
      <textarea
        value={content}
        onChange={(event) => setContent(event.target.value)}
        className="min-h-36 w-full resize-y rounded-[1.5rem] border border-slate-200/70 bg-white/70 p-4 text-sm leading-6 text-slate-900 outline-none backdrop-blur focus:border-violet-400 dark:border-white/10 dark:bg-white/10 dark:text-white"
      />
      <div className="mt-3 flex flex-wrap items-center gap-2">
        <button
          onClick={() => void startRun(content)}
          disabled={loading || !content.trim()}
          className="inline-flex items-center gap-2 rounded-2xl bg-gradient-to-r from-violet-600 to-blue-600 px-5 py-3 text-sm font-semibold text-white shadow-lg shadow-indigo-500/25 disabled:opacity-50"
        >
          <Play size={16} />
          Run agent workflow
        </button>
        <label className="inline-flex cursor-pointer items-center gap-2 rounded-2xl border border-slate-200/70 bg-white/60 px-5 py-3 text-sm font-semibold text-slate-700 backdrop-blur dark:border-white/10 dark:bg-white/10 dark:text-slate-200">
          <Upload size={16} />
          Upload evidence
          <input
            type="file"
            accept=".txt,.pdf,text/plain,application/pdf"
            className="sr-only"
            onChange={(event) => {
              const file = event.target.files?.[0];
              if (file) void upload(file);
            }}
          />
        </label>
      </div>
    </section>
  );
}
