import { Route, Routes } from "react-router-dom";
import { AppLayout } from "../layouts/AppLayout";
import { ApprovalPage } from "../pages/ApprovalPage";
import { AuthPage } from "../pages/AuthPage";
import { ComparisonPage } from "../pages/ComparisonPage";
import { KnowledgePage } from "../pages/KnowledgePage";
import { LandingPage } from "../pages/LandingPage";
import { PricingPage } from "../pages/PricingPage";
import { ProjectDashboardPage } from "../pages/ProjectDashboardPage";
import { RFQPage } from "../pages/RFQPage";
import { ResearchPage } from "../pages/ResearchPage";
import { RunHistoryPage } from "../pages/RunHistoryPage";
import { SupplierPage } from "../pages/SupplierPage";
import { WorkspacePage } from "../pages/WorkspacePage";

export function AppRoutes() {
  return (
    <Routes>
      <Route path="/" element={<LandingPage />} />
      <Route path="/pricing" element={<PricingPage />} />
      <Route path="/login" element={<AuthPage />} />
      <Route path="/signup" element={<AuthPage />} />
      <Route element={<AppLayout />}>
        <Route path="/dashboard" element={<ProjectDashboardPage />} />
        <Route path="/playground" element={<WorkspacePage />} />
        <Route path="/workspace" element={<WorkspacePage />} />
        <Route path="/research" element={<ResearchPage />} />
        <Route path="/suppliers" element={<SupplierPage />} />
        <Route path="/comparisons" element={<ComparisonPage />} />
        <Route path="/knowledge" element={<KnowledgePage />} />
        <Route path="/rfqs" element={<RFQPage />} />
        <Route path="/approvals" element={<ApprovalPage />} />
        <Route path="/runs" element={<RunHistoryPage />} />
      </Route>
    </Routes>
  );
}
