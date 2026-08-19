import { CitationDrawer } from "../components/CitationDrawer";
import { SupplierTable } from "../components/SupplierTable";

export function SupplierPage() {
  return (
    <div className="grid gap-4 xl:grid-cols-[minmax(0,1fr)_420px]">
      <SupplierTable />
      <CitationDrawer />
    </div>
  );
}
