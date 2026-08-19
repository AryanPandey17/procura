import {
  BarChart3,
  Bot,
  CheckCircle2,
  ClipboardList,
  Database,
  FileClock,
  Home,
  Search,
} from "lucide-react";
import { NavLink, Outlet } from "react-router-dom";
import { useApp } from "../hooks/useApp";
import { CommandPalette } from "../components/ui/CommandPalette";
import { ThemeToggle } from "../components/ui/ThemeToggle";
import { StatusBadge } from "../components/ui/StatusBadge";
import { Toast } from "../components/ui/Toast";

const navItems = [
  { to: "/playground", label: "Playground", icon: Home },
  { to: "/dashboard", label: "Dashboard", icon: BarChart3 },
  { to: "/research", label: "Research", icon: Search },
  { to: "/suppliers", label: "Suppliers", icon: Database },
  { to: "/comparisons", label: "Compare", icon: BarChart3 },
  { to: "/rfqs", label: "RFQs", icon: ClipboardList },
  { to: "/approvals", label: "Approvals", icon: CheckCircle2 },
  { to: "/runs", label: "Run History", icon: FileClock },
];

export function AppLayout() {
  const { project, run, loading, error } = useApp();

  return (
    <div className="min-h-screen text-slate-950 dark:text-slate-100">
      <div className="pointer-events-none fixed inset-0 grid-bg opacity-70" />
      <aside className="fixed inset-y-0 left-0 z-20 hidden w-72 border-r border-slate-200/70 bg-white/80 backdrop-blur-2xl lg:block dark:border-white/10 dark:bg-slate-950/70">
        <div className="flex h-20 items-center gap-3 border-b border-slate-200/70 px-5 dark:border-white/10">
          <div className="grid h-11 w-11 place-items-center rounded-2xl bg-gradient-to-br from-violet-600 to-blue-500 text-white shadow-lg shadow-violet-500/30">
            <Bot size={18} />
          </div>
          <div>
            <div className="text-sm font-semibold">ProcuraIQ</div>
            <div className="text-xs text-slate-500 dark:text-slate-400">Agentic business demo</div>
          </div>
        </div>
        <nav className="space-y-1 px-3 py-4">
          {navItems.map((item) => {
            const Icon = item.icon;
            return (
              <NavLink
                key={item.to}
                to={item.to}
                className={({ isActive }) =>
                  [
                    "flex items-center gap-3 rounded-2xl px-3 py-3 text-sm font-medium transition",
                    isActive
                      ? "bg-gradient-to-r from-violet-600 to-blue-600 text-white shadow-lg shadow-indigo-500/20"
                      : "text-slate-600 hover:bg-slate-100 hover:text-slate-950 dark:text-slate-300 dark:hover:bg-white/10 dark:hover:text-white",
                  ].join(" ")
                }
              >
                <Icon size={17} />
                {item.label}
              </NavLink>
            );
          })}
        </nav>
        <div className="absolute bottom-0 left-0 right-0 border-t border-slate-200/70 p-4 dark:border-white/10">
          <div className="rounded-2xl bg-slate-100/80 p-4 text-xs text-slate-600 dark:bg-white/10 dark:text-slate-300">
            <div className="font-medium text-slate-950 dark:text-white">{project?.name ?? "No project loaded"}</div>
            <div className="mt-2">
              <StatusBadge status={run?.status ?? "idle"} />
            </div>
          </div>
        </div>
      </aside>

      <div className="relative lg:pl-72">
        <header className="sticky top-0 z-10 flex h-20 items-center justify-between border-b border-slate-200/70 bg-white/70 px-4 backdrop-blur-2xl md:px-6 dark:border-white/10 dark:bg-slate-950/70">
          <div>
            <div className="text-sm font-semibold text-slate-950 dark:text-white">{project?.name ?? "Loading workspace"}</div>
            <div className="text-xs text-slate-500 dark:text-slate-400">
              {run ? `${run.current_node ?? "workflow"} · ${run.status}` : "Mock-safe business intelligence"}
            </div>
          </div>
          <div className="flex flex-1 items-center justify-end gap-3 pl-4">
            <CommandPalette />
            {loading ? <span className="text-xs text-slate-500 dark:text-slate-400">Syncing</span> : null}
            <ThemeToggle />
          </div>
        </header>
        <Toast message={error} />
        <main className="mx-auto max-w-[1920px] px-4 py-6 md:px-6 2xl:px-10">
          <Outlet />
        </main>
      </div>
    </div>
  );
}
