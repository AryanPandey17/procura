import { Eye, Lock, Mail, Network } from "lucide-react";
import { Link, useLocation } from "react-router-dom";
import { AgentNetworkPreview } from "../components/marketing/AgentNetworkPreview";
import { ThemeToggle } from "../components/ui/ThemeToggle";

export function AuthPage() {
  const isSignup = useLocation().pathname.includes("signup");
  return (
    <div className="grid min-h-screen text-slate-950 lg:grid-cols-2 dark:text-white">
      <section className="relative hidden overflow-hidden bg-slate-950 p-10 text-white lg:block">
        <div className="absolute inset-0 grid-bg opacity-40" />
        <div className="relative flex h-full flex-col justify-between">
          <Link to="/" className="flex items-center gap-3 text-lg font-semibold">
            <Network />
            ProcuraIQ
          </Link>
          <AgentNetworkPreview />
          <p className="max-w-lg text-sm leading-6 text-white/70">
            Approval-safe AI sourcing with citations, supplier scoring and explainable workflow traces.
          </p>
        </div>
      </section>
      <section className="flex items-center justify-center p-4">
        <div className="absolute right-5 top-5">
          <ThemeToggle />
        </div>
        <div className="glass-panel w-full max-w-md rounded-[2rem] p-8">
          <h1 className="text-3xl font-semibold">{isSignup ? "Create account" : "Welcome back"}</h1>
          <p className="mt-2 text-sm text-slate-500 dark:text-slate-400">
            Demo authentication UI. Backend auth remains mock-profile based locally.
          </p>
          <button className="mt-6 w-full rounded-2xl border border-slate-200 bg-white px-4 py-3 text-sm font-semibold dark:border-white/10 dark:bg-white/10">
            Continue with Google
          </button>
          <div className="my-5 text-center text-xs text-slate-400">or use email</div>
          <form className="space-y-3">
            <label className="relative block">
              <Mail className="absolute left-4 top-1/2 -translate-y-1/2 text-slate-400" size={17} />
              <input className="h-12 w-full rounded-2xl border border-slate-200 bg-white/70 pl-11 pr-4 outline-none dark:border-white/10 dark:bg-white/10" placeholder="Email" type="email" />
            </label>
            <label className="relative block">
              <Lock className="absolute left-4 top-1/2 -translate-y-1/2 text-slate-400" size={17} />
              <input className="h-12 w-full rounded-2xl border border-slate-200 bg-white/70 pl-11 pr-11 outline-none dark:border-white/10 dark:bg-white/10" placeholder="Password" type="password" />
              <Eye className="absolute right-4 top-1/2 -translate-y-1/2 text-slate-400" size={17} />
            </label>
            <button className="w-full rounded-2xl bg-gradient-to-r from-violet-600 to-blue-600 px-4 py-3 text-sm font-semibold text-white">
              {isSignup ? "Sign up" : "Log in"}
            </button>
          </form>
          <p className="mt-5 text-center text-sm text-slate-500">
            {isSignup ? "Already have an account?" : "New here?"}{" "}
            <Link className="font-semibold text-violet-600" to={isSignup ? "/login" : "/signup"}>
              {isSignup ? "Log in" : "Create one"}
            </Link>
          </p>
        </div>
      </section>
    </div>
  );
}
