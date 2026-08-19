import {
  Archive,
  BadgeCheck,
  ClipboardList,
  Compass,
  FileSearch,
  Handshake,
  Mail,
  Radar,
  Scale,
  ShieldCheck,
  Sparkles,
  Telescope,
  type LucideIcon,
} from "lucide-react";

export type AgentDefinition = {
  name: string;
  specialty: string;
  icon: LucideIcon;
};

export const agents: AgentDefinition[] = [
  { name: "@Orchestrator", specialty: "Business workflow lead", icon: Compass },
  { name: "@RequirementAnalyst", specialty: "Intent and brief extraction", icon: FileSearch },
  { name: "@MarketResearcher", specialty: "Market and customer signals", icon: Telescope },
  { name: "@ProductStrategist", specialty: "Offer and product strategy", icon: Sparkles },
  { name: "@RAGRetriever", specialty: "Retrieval and citations", icon: Archive },
  { name: "@SupplierScout", specialty: "Vendor discovery", icon: Radar },
  { name: "@Verifier", specialty: "Evidence and risk", icon: ShieldCheck },
  { name: "@ComparisonAnalyst", specialty: "Business trade-off scoring", icon: Scale },
  { name: "@RFQSpecialist", specialty: "RFQ drafting", icon: ClipboardList },
  { name: "@Negotiator", specialty: "Counteroffer strategy", icon: Handshake },
  { name: "@CommunicationsAgent", specialty: "Approval-safe drafts", icon: Mail },
  { name: "@ReviewerGuardrail", specialty: "Approval checkpoint", icon: BadgeCheck },
];
