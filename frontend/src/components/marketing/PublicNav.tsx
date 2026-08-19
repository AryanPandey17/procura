import { Bot, Menu } from "lucide-react";
import { Link, NavLink } from "react-router-dom";
import { ThemeToggle } from "../ui/ThemeToggle";

const links = [
  { to: "/playground", label: "Playground" },
  { to: "/dashboard", label: "Dashboard" },
  { to: "/pricing", label: "Pricing" },
  { to: "/login", label: "Login" },
];

export function PublicNav() {
  return (
    <header className="sticky top-0 z-40 border-b border-slate-200/60 bg-white/70 backdrop-blur-2xl dark:border-white/10 dark:bg-slate-950/70">
      <div className="mx-auto flex h-20 max-w-7xl items-center justify-between px-4 sm:px-6 xl:px-0">
        <Link to="/" className="flex items-center gap-3">
          <div className="grid h-11 w-11 place-items-center rounded-2xl bg-gradient-to-br from-violet-600 to-blue-500 text-white shadow-lg shadow-violet-500/30">
            <Bot size={20} />
          </div>
          <div>
            <div className="font-semibold text-slate-950 dark:text-white">ProcuraIQ</div>
            <div className="text-xs text-slate-500 dark:text-slate-400">AI business command center</div>
          </div>
        </Link>
        <nav className="hidden items-center gap-2 md:flex">
          {links.map((link) => (
            <NavLink
              key={link.to}
              to={link.to}
              className={({ isActive }) =>
                [
                  "rounded-full px-4 py-2 text-sm font-medium transition",
                  isActive
                    ? "bg-slate-950 text-white dark:bg-white dark:text-slate-950"
                    : "text-slate-600 hover:bg-slate-100 dark:text-slate-300 dark:hover:bg-white/10",
                ].join(" ")
              }
            >
              {link.label}
            </NavLink>
          ))}
        </nav>
        <div className="flex items-center gap-2">
          <ThemeToggle />
          <Link
            to="/signup"
            className="hidden rounded-2xl bg-gradient-to-r from-violet-600 to-blue-600 px-4 py-2 text-sm font-semibold text-white shadow-lg shadow-indigo-500/25 sm:inline-flex"
          >
            Start free
          </Link>
          <button className="grid h-10 w-10 place-items-center rounded-2xl border border-slate-200/70 bg-white/70 text-slate-700 md:hidden dark:border-white/10 dark:bg-white/10 dark:text-white">
            <Menu size={18} />
          </button>
        </div>
      </div>
    </header>
  );
}
