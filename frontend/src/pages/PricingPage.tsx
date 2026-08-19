import { useState } from "react";
import { Check } from "lucide-react";
import { PublicNav } from "../components/marketing/PublicNav";

const tiers = [
  { name: "Starter", monthly: 2999, tasks: "250 agent tasks", rag: "2 GB RAG storage" },
  { name: "Growth", monthly: 9999, tasks: "2,000 agent tasks", rag: "25 GB RAG storage", recommended: true },
  { name: "Enterprise", monthly: 24999, tasks: "Custom agent limits", rag: "Custom RAG storage" },
];

export function PricingPage() {
  const [yearly, setYearly] = useState(true);
  return (
    <div className="min-h-screen text-slate-950 dark:text-white">
      <PublicNav />
      <main className="mx-auto max-w-7xl px-4 py-14 sm:px-6 xl:px-0">
        <div className="mx-auto max-w-3xl text-center">
          <h1 className="text-5xl font-semibold">Pricing for every sourcing team</h1>
          <p className="mt-4 text-slate-600 dark:text-slate-300">Placeholder ₹ pricing until billing is configured.</p>
          <div className="mt-6 inline-flex rounded-2xl bg-slate-100 p-1 dark:bg-white/10">
            {[
              ["monthly", false],
              ["yearly", true],
            ].map(([label, value]) => (
              <button
                key={label as string}
                onClick={() => setYearly(Boolean(value))}
                className={[
                  "rounded-xl px-4 py-2 text-sm font-medium",
                  yearly === value ? "bg-white shadow dark:bg-slate-950" : "text-slate-500",
                ].join(" ")}
              >
                {label as string}
              </button>
            ))}
          </div>
        </div>
        <div className="mt-12 grid gap-5 lg:grid-cols-3">
          {tiers.map((tier) => (
            <div key={tier.name} className={["glass-panel rounded-[2rem] p-6", tier.recommended ? "aurora-border" : ""].join(" ")}>
              {tier.recommended ? <div className="mb-4 inline-flex rounded-full bg-violet-500/10 px-3 py-1 text-xs font-semibold text-violet-600 dark:text-violet-200">Recommended</div> : null}
              <h2 className="text-2xl font-semibold">{tier.name}</h2>
              <div className="mt-4 text-4xl font-semibold">₹{(yearly ? tier.monthly * 10 : tier.monthly).toLocaleString()}</div>
              <div className="text-sm text-slate-500">{yearly ? "per year" : "per month"}</div>
              <ul className="mt-6 space-y-3 text-sm">
                {[tier.tasks, tier.rag, "Human approval checkpoints", "Citation-backed reports", "Mock-safe local mode"].map((item) => (
                  <li key={item} className="flex gap-2">
                    <Check size={16} className="text-violet-500" />
                    {item}
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </div>
        <div className="mt-10 glass-panel rounded-[2rem] p-6">
          <h2 className="text-xl font-semibold">Feature comparison</h2>
          <div className="mt-4 grid gap-3 text-sm md:grid-cols-3">
            {["LangGraph runs", "RAG source drawer", "Approval audit trail", "Supplier scoring", "RFQ drafts", "Mock providers"].map((feature) => (
              <div key={feature} className="rounded-2xl bg-slate-100 p-4 dark:bg-white/10">{feature}</div>
            ))}
          </div>
        </div>
      </main>
    </div>
  );
}
