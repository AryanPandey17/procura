import { Sparkles } from "lucide-react";

type Props = {
  title: string;
  detail: string;
  score: string;
};

export function ProductCard({ title, detail, score }: Props) {
  return (
    <article className="glass-panel rounded-2xl p-5">
      <div className="flex items-start justify-between gap-4">
        <div>
          <h3 className="font-semibold text-slate-950 dark:text-white">{title}</h3>
          <p className="mt-2 text-sm leading-6 text-slate-600 dark:text-slate-300">{detail}</p>
        </div>
        <div className="grid h-11 w-11 place-items-center rounded-2xl bg-gradient-to-br from-violet-600 to-blue-500 text-white">
          <Sparkles size={18} />
        </div>
      </div>
      <div className="mt-4 rounded-full bg-slate-100 p-1 dark:bg-white/10">
        <div className="h-2 rounded-full bg-gradient-to-r from-violet-600 to-blue-500" style={{ width: score }} />
      </div>
    </article>
  );
}
