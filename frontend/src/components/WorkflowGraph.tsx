import ReactFlow, { Background, Controls, type Edge, type Node } from "reactflow";
import "reactflow/dist/style.css";
import { useApp } from "../hooks/useApp";

const nodes: Node[] = [
  { id: "ingest_input", position: { x: 0, y: 80 }, data: { label: "Ingest" } },
  { id: "understand_requirements", position: { x: 150, y: 80 }, data: { label: "Requirements" } },
  { id: "create_research_plan", position: { x: 330, y: 80 }, data: { label: "Plan" } },
  { id: "parallel", position: { x: 500, y: 80 }, data: { label: "Parallel agents" } },
  { id: "verify_and_score_evidence", position: { x: 700, y: 80 }, data: { label: "Verify" } },
  { id: "compare_products_and_suppliers", position: { x: 870, y: 80 }, data: { label: "Compare" } },
  { id: "human_approval", position: { x: 1050, y: 80 }, data: { label: "Approval" } },
  { id: "draft_or_send_supplier_message", position: { x: 1230, y: 80 }, data: { label: "Mock send" } },
];

const edges: Edge[] = [
  { id: "e1", source: "ingest_input", target: "understand_requirements" },
  { id: "e2", source: "understand_requirements", target: "create_research_plan" },
  { id: "e3", source: "create_research_plan", target: "parallel" },
  { id: "e4", source: "parallel", target: "verify_and_score_evidence" },
  { id: "e5", source: "verify_and_score_evidence", target: "compare_products_and_suppliers" },
  { id: "e6", source: "compare_products_and_suppliers", target: "human_approval" },
  { id: "e7", source: "human_approval", target: "draft_or_send_supplier_message" },
];

export function WorkflowGraph() {
  const { run } = useApp();
  const active = run?.current_node;
  const styledNodes = nodes.map((node) => ({
    ...node,
    style: {
      border: node.id === active ? "2px solid #8b5cf6" : "1px solid #cbd5e1",
      borderRadius: 16,
      fontSize: 12,
      background: node.id === active ? "#ede9fe" : "#ffffff",
      color: "#0f172a",
    },
  }));

  return (
    <section className="glass-panel rounded-[2rem] p-5">
      <h2 className="text-lg font-semibold text-slate-950 dark:text-white">Animated LangGraph Workflow</h2>
      <div className="mt-3 h-64 rounded-[1.5rem] border border-slate-200/70 bg-white/50 dark:border-white/10 dark:bg-slate-950/40">
        <ReactFlow nodes={styledNodes} edges={edges} fitView nodesDraggable={false} nodesConnectable={false}>
          <Background />
          <Controls showInteractive={false} />
        </ReactFlow>
      </div>
    </section>
  );
}
