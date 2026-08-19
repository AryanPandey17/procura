import { motion } from "framer-motion";
import { ArrowRight, CheckCircle2, FileSearch, ShieldCheck, Sparkles, Workflow } from "lucide-react";
import { Link } from "react-router-dom";
import { agentAvatars } from "../constants/agentAvatars";
import { AgentNetworkPreview } from "../components/marketing/AgentNetworkPreview";
import { PublicNav } from "../components/marketing/PublicNav";
import { AgentAvatar } from "../components/ui/AgentAvatar";
import { ProductCard } from "../components/cards/ProductCard";

const features = [
  {
    icon: Sparkles,
    title: "Business strategy",
    text: "Turn fuzzy startup, growth and operations questions into structured action plans.",
  },
  {
    icon: FileSearch,
    title: "Multimodal RAG",
    text: "Index documents and source chunks so every claim can trace back to evidence.",
  },
  {
    icon: ShieldCheck,
    title: "Risk-aware decisions",
    text: "Expose missing evidence, assumptions, conflicts and transparent confidence labels.",
  },
  {
    icon: Workflow,
    title: "Approval-safe actions",
    text: "Draft business assets, RFQs and messages while blocking irreversible actions until humans approve.",
  },
];

const faqs = [
  ["Does it require paid API keys?", "No. The current local demo runs in deterministic mock mode."],
  ["Can it help beyond procurement?", "Yes. General business prompts now generate strategy, validation, go-to-market, operations, risks and next actions."],
  ["Can it send real emails?", "The workflow is designed for external actions, but sending is approval-gated and mocked locally."],
  ["Are claims invented?", "No. Unsupported claims are labeled as missing evidence or inference."],
];

export function LandingPage() {
  return (
    <div className="min-h-screen overflow-hidden text-slate-950 dark:text-white">
      <PublicNav />
      <main>
        <section className="relative mx-auto grid max-w-7xl gap-10 px-4 py-16 sm:px-6 lg:grid-cols-[1fr_0.9fr] lg:py-24 xl:px-0">
          <div className="absolute left-1/2 top-10 -z-10 h-96 w-96 -translate-x-1/2 rounded-full bg-violet-500/20 blur-3xl" />
          <motion.div initial={{ opacity: 0, y: 18 }} animate={{ opacity: 1, y: 0 }}>
            <div className="inline-flex rounded-full border border-violet-400/30 bg-violet-500/10 px-4 py-2 text-sm font-medium text-violet-700 dark:text-violet-200">
              Agentic business intelligence, grounded by evidence
            </div>
            <h1 className="mt-6 max-w-4xl text-5xl font-semibold leading-tight tracking-tight sm:text-6xl xl:text-7xl">
              Build smarter with an AI agent team that knows when to stop.
            </h1>
            <p className="mt-6 max-w-2xl text-lg leading-8 text-slate-600 dark:text-slate-300">
              ProcuraIQ turns business questions into strategy, market thinking, product plans, supplier intelligence,
              RFQs and approval-safe communication drafts.
            </p>
            <div className="mt-8 flex flex-wrap gap-3">
              <Link
                to="/playground"
                className="inline-flex items-center gap-2 rounded-2xl bg-gradient-to-r from-violet-600 to-blue-600 px-5 py-3 text-sm font-semibold text-white shadow-xl shadow-indigo-500/25"
              >
                Open playground
                <ArrowRight size={17} />
              </Link>
              <Link
                to="/pricing"
                className="rounded-2xl border border-slate-200/80 bg-white/70 px-5 py-3 text-sm font-semibold text-slate-800 backdrop-blur dark:border-white/10 dark:bg-white/10 dark:text-white"
              >
                View pricing
              </Link>
            </div>
          </motion.div>
          <AgentNetworkPreview />
        </section>

        <section className="mx-auto grid max-w-7xl gap-4 px-4 py-10 sm:px-6 md:grid-cols-2 xl:grid-cols-4 xl:px-0">
          {features.map((feature) => {
            const Icon = feature.icon;
            return (
              <div key={feature.title} className="glass-panel rounded-[1.5rem] p-6">
                <div className="grid h-12 w-12 place-items-center rounded-2xl bg-gradient-to-br from-violet-600 to-blue-500 text-white">
                  <Icon size={20} />
                </div>
                <h2 className="mt-5 text-lg font-semibold">{feature.title}</h2>
                <p className="mt-2 text-sm leading-6 text-slate-600 dark:text-slate-300">{feature.text}</p>
              </div>
            );
          })}
        </section>

        <section className="mx-auto grid max-w-7xl gap-5 px-4 py-10 sm:px-6 lg:grid-cols-3 xl:px-0">
          <ProductCard title="Business model" detail="Start service-assisted, validate demand, then productize repeated delivery." score="82%" />
          <ProductCard title="Customer focus" detail="Pick one buyer, one painful workflow and one measurable outcome." score="80%" />
          <ProductCard title="Evidence risk" detail="Live market size, pricing and regulations still need real validation." score="42%" />
        </section>

        <section className="mx-auto max-w-7xl px-4 py-14 sm:px-6 xl:px-0">
          <div className="mb-6 flex items-end justify-between gap-4">
            <div>
              <h2 className="text-3xl font-semibold">Specialized agent roster</h2>
              <p className="mt-2 text-slate-600 dark:text-slate-300">Distinct roles, one approval-safe operating model.</p>
            </div>
          </div>
          <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
            {agentAvatars.map((agent) => (
              <div key={agent.key} className="glass-panel rounded-2xl p-4">
                <AgentAvatar agent={agent} />
                <p className="mt-3 text-xs leading-5 text-slate-500 dark:text-slate-400">{agent.personality}</p>
              </div>
            ))}
          </div>
        </section>

        <section className="mx-auto grid max-w-7xl gap-5 px-4 py-14 sm:px-6 lg:grid-cols-3 xl:px-0">
          {["Founder", "Operations lead", "Risk reviewer"].map((person, index) => (
            <div key={person} className="glass-panel rounded-[1.5rem] p-6">
              <div className="flex gap-1 text-violet-500">
                {Array.from({ length: 5 }).map((_, star) => (
                  <CheckCircle2 key={star} size={15} />
                ))}
              </div>
              <p className="mt-4 text-sm leading-6 text-slate-600 dark:text-slate-300">
                “The demo makes evidence gaps visible before anyone can take a business action. That is the part that
                feels production-minded.”
              </p>
              <div className="mt-4 text-sm font-semibold">{person} #{index + 1}</div>
            </div>
          ))}
        </section>

        <section className="mx-auto max-w-5xl px-4 py-14 sm:px-6 xl:px-0">
          <div className="glass-panel rounded-[2rem] p-8">
            <h2 className="text-3xl font-semibold">FAQs</h2>
            <div className="mt-6 divide-y divide-slate-200/70 dark:divide-white/10">
              {faqs.map(([question, answer]) => (
                <details key={question} className="py-4">
                  <summary className="cursor-pointer font-medium">{question}</summary>
                  <p className="mt-2 text-sm text-slate-600 dark:text-slate-300">{answer}</p>
                </details>
              ))}
            </div>
            <div className="mt-8 flex flex-wrap items-center justify-between gap-4 rounded-2xl bg-gradient-to-r from-violet-600 to-blue-600 p-5 text-white">
              <div>
                <div className="text-lg font-semibold">Ready to run the business graph?</div>
                <div className="text-sm text-white/75">Launch the mock-safe strategy workflow locally.</div>
              </div>
              <Link to="/playground" className="rounded-2xl bg-white px-4 py-2 text-sm font-semibold text-slate-950">
                Start now
              </Link>
            </div>
          </div>
        </section>
      </main>
    </div>
  );
}
