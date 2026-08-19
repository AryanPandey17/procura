import { motion } from "framer-motion";
import { agentAvatars } from "../../constants/agentAvatars";
import { AgentAvatar } from "../ui/AgentAvatar";

export function AgentNetworkPreview() {
  const visible = agentAvatars.slice(0, 7);
  return (
    <div className="relative overflow-hidden rounded-[2rem] border border-white/20 bg-slate-950 p-5 text-white shadow-2xl shadow-indigo-950/30">
      <div className="absolute inset-0 grid-bg opacity-40" />
      <div className="absolute -left-20 -top-24 h-72 w-72 rounded-full bg-violet-500/30 blur-3xl" />
      <div className="absolute -bottom-24 right-0 h-72 w-72 rounded-full bg-blue-500/30 blur-3xl" />
      <div className="relative space-y-4">
        <div className="rounded-2xl border border-white/10 bg-white/10 p-4 backdrop-blur">
          <div className="text-xs uppercase tracking-[0.2em] text-cyan-200">Business request</div>
          <div className="mt-2 text-lg font-semibold">
            “Help me start a profitable AI business for small businesses.”
          </div>
        </div>
        <div className="grid gap-3 sm:grid-cols-2">
          {visible.map((agent, index) => (
            <motion.div
              key={agent.key}
              initial={{ opacity: 0, y: 12 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: index * 0.05 }}
              className="rounded-2xl border border-white/10 bg-white/10 p-3 backdrop-blur"
            >
              <AgentAvatar agent={agent} size="sm" />
            </motion.div>
          ))}
        </div>
      </div>
    </div>
  );
}
