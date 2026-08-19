import {
  BadgeCheck,
  Boxes,
  BrainCircuit,
  ChartNoAxesCombined,
  ClipboardCheck,
  Compass,
  FileSearch,
  Handshake,
  Landmark,
  MailCheck,
  Route,
  ScanSearch,
  ShieldCheck,
  Truck,
  type LucideIcon,
} from "lucide-react";

export type AgentAvatarDefinition = {
  key: string;
  name: string;
  role: string;
  personality: string;
  gradient: string;
  icon: LucideIcon;
};

export const agentAvatars: AgentAvatarDefinition[] = [
  {
    key: "manager",
    name: "Manager",
    role: "Plans business missions",
    personality: "decisive, calm, systems-minded",
    gradient: "from-violet-600 via-indigo-600 to-blue-500",
    icon: Compass,
  },
  {
    key: "market",
    name: "Market Researcher",
    role: "Finds demand signals",
    personality: "curious, wide-lens, skeptical",
    gradient: "from-blue-600 via-cyan-500 to-indigo-500",
    icon: ChartNoAxesCombined,
  },
  {
    key: "product",
    name: "Product Researcher",
    role: "Turns pain points into briefs",
    personality: "inventive, practical, detail-aware",
    gradient: "from-fuchsia-600 via-violet-600 to-indigo-500",
    icon: BrainCircuit,
  },
  {
    key: "rag",
    name: "RAG Analyst",
    role: "Cites exact source chunks",
    personality: "precise, archival, evidence-first",
    gradient: "from-indigo-700 via-blue-600 to-sky-500",
    icon: FileSearch,
  },
  {
    key: "supplier",
    name: "Supplier Scout",
    role: "Discovers vendors when needed",
    personality: "fast, filter-savvy, commercial",
    gradient: "from-blue-700 via-indigo-500 to-violet-500",
    icon: ScanSearch,
  },
  {
    key: "verification",
    name: "Verification Agent",
    role: "Scores trust and risk",
    personality: "careful, grounded, skeptical",
    gradient: "from-emerald-500 via-blue-500 to-indigo-600",
    icon: ShieldCheck,
  },
  {
    key: "comparison",
    name: "Comparison Agent",
    role: "Ranks business trade-offs",
    personality: "balanced, numeric, transparent",
    gradient: "from-violet-700 via-purple-500 to-blue-500",
    icon: Boxes,
  },
  {
    key: "rfq",
    name: "RFQ Agent",
    role: "Creates structured RFQs",
    personality: "organized, concise, contract-aware",
    gradient: "from-indigo-600 via-violet-500 to-fuchsia-500",
    icon: ClipboardCheck,
  },
  {
    key: "negotiation",
    name: "Negotiation Agent",
    role: "Drafts non-binding counters",
    personality: "tactful, analytical, firm",
    gradient: "from-blue-600 via-violet-500 to-purple-600",
    icon: Handshake,
  },
  {
    key: "compliance",
    name: "Compliance Agent",
    role: "Blocks unsafe actions",
    personality: "protective, auditable, patient",
    gradient: "from-slate-800 via-indigo-700 to-violet-600",
    icon: BadgeCheck,
  },
  {
    key: "logistics",
    name: "Logistics Agent",
    role: "Flags timing and shipping risk",
    personality: "route-aware, practical, punctual",
    gradient: "from-cyan-600 via-blue-600 to-indigo-700",
    icon: Truck,
  },
  {
    key: "communications",
    name: "Communications Agent",
    role: "Drafts approval-safe messages",
    personality: "polished, direct, approval-safe",
    gradient: "from-purple-600 via-blue-600 to-cyan-500",
    icon: MailCheck,
  },
  {
    key: "finance",
    name: "Margin Analyst",
    role: "Frames cost and margin signals",
    personality: "measured, numeric, ROI-minded",
    gradient: "from-violet-600 via-slate-700 to-blue-600",
    icon: Landmark,
  },
  {
    key: "routing",
    name: "Workflow Router",
    role: "Moves tasks through LangGraph",
    personality: "steady, procedural, resilient",
    gradient: "from-indigo-500 via-blue-500 to-violet-600",
    icon: Route,
  },
];
