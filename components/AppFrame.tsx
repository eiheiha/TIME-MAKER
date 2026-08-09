"use client";

import { usePathname } from "next/navigation";
import { motion } from "framer-motion";
import { useStore } from "@/lib/store";
import BottomNav from "./BottomNav";
import QuickRecordSheet from "./QuickRecordSheet";
import AISheet from "./AISheet";
import AIResult from "./AIResult";
import LongReview from "./LongReview";
import MeSheet from "./MeSheet";
import DialogHost from "./DialogHost";
import Icon from "./Icon";

function StatusBar() {
  return (
    <div className="sb">
      <span>9:41</span>
      <span className="r">
        <Icon name="ic-wifi" className="i14" />
        <Icon name="ic-batt" className="i14" />
      </span>
    </div>
  );
}

export default function AppFrame({ children }: { children: React.ReactNode }) {
  const toast = useStore((s) => s.toast);
  const pathname = usePathname() ?? "";
  return (
    <div className="app-root">
      <div className="phone">
        <StatusBar />
        <div className="screen">
          <motion.div
            key={pathname}
            initial={{ opacity: 0, y: 8 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.22, ease: "easeOut" }}
          >
            {children}
          </motion.div>
        </div>
        <BottomNav />
        <QuickRecordSheet />
        <AISheet />
        <AIResult />
        <LongReview />
        <MeSheet />
        <DialogHost />
        <div id="toast" className={toast ? "show" : ""}>
          {toast}
        </div>
      </div>
    </div>
  );
}
