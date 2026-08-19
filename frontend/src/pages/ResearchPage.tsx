import { RunTimeline } from "../components/RunTimeline";
import { WorkflowGraph } from "../components/WorkflowGraph";

export function ResearchPage() {
  return (
    <div className="grid gap-4 xl:grid-cols-[minmax(0,1fr)_420px]">
      <WorkflowGraph />
      <RunTimeline />
    </div>
  );
}
