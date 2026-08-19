import { AnimatePresence, motion } from "framer-motion";
import { ShieldCheck, X } from "lucide-react";
import type { ApprovalRequest } from "../../types/api";

type Props = {
  approval?: ApprovalRequest;
  loading?: boolean;
  onApprove: (approval: ApprovalRequest) => void;
};

export function ApprovalModal({ approval, loading, onApprove }: Props) {
  return (
    <AnimatePresence>
      {approval ? (
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          exit={{ opacity: 0 }}
          className="fixed inset-0 z-50 grid place-items-center bg-slate-950/70 p-4 backdrop-blur"
        >
          <motion.div
            initial={{ scale: 0.96, y: 20 }}
            animate={{ scale: 1, y: 0 }}
            exit={{ scale: 0.96, y: 20 }}
            className="glass-panel max-w-xl rounded-[2rem] p-6"
          >
            <div className="flex items-start justify-between gap-4">
              <div className="flex items-center gap-3">
                <div className="grid h-12 w-12 place-items-center rounded-2xl bg-gradient-to-br from-violet-600 to-blue-500 text-white">
                  <ShieldCheck size={22} />
                </div>
                <div>
                  <h2 className="text-lg font-semibold text-slate-950 dark:text-white">Human approval required</h2>
                  <p className="text-sm text-slate-500 dark:text-slate-400">This action cannot continue autonomously.</p>
                </div>
              </div>
              <button className="grid h-9 w-9 place-items-center rounded-2xl bg-slate-100 text-slate-500 dark:bg-white/10">
                <X size={16} />
              </button>
            </div>
            <div className="mt-5 rounded-2xl border border-slate-200/70 bg-white/60 p-4 text-sm dark:border-white/10 dark:bg-white/5">
              <div className="font-medium text-slate-950 dark:text-white">{approval.summary}</div>
              <div className="mt-2 text-slate-500 dark:text-slate-400">{approval.action_type}</div>
            </div>
            <button
              onClick={() => onApprove(approval)}
              disabled={loading}
              className="mt-5 w-full rounded-2xl bg-gradient-to-r from-violet-600 to-blue-600 px-4 py-3 text-sm font-semibold text-white shadow-lg shadow-indigo-500/25 disabled:opacity-50"
            >
              Approve and resume workflow
            </button>
          </motion.div>
        </motion.div>
      ) : null}
    </AnimatePresence>
  );
}
