import { ComparisonPanel } from "../components/ComparisonPanel";
import { SupplierTable } from "../components/SupplierTable";
import { ComparisonTable } from "../components/tables/ComparisonTable";

export function ComparisonPage() {
  return (
    <div className="space-y-4">
      <ComparisonPanel />
      <ComparisonTable />
      <SupplierTable />
    </div>
  );
}
