import { ApprovalPanel } from "../components/ApprovalPanel";
import { MessagePanel } from "../components/MessagePanel";

export function ApprovalPage() {
  return (
    <div className="grid gap-4 xl:grid-cols-[420px_minmax(0,1fr)]">
      <ApprovalPanel />
      <MessagePanel />
    </div>
  );
}
