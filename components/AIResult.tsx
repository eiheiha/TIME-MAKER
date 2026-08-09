"use client";

import { Fragment } from "react";
import { AnimatePresence, motion } from "framer-motion";
import { useStore } from "@/lib/store";
import Icon from "./Icon";

export default function AIResult() {
  const aiResult = useStore((s) => s.aiResult);
  const close = useStore((s) => s.closeAIResult);

  return (
    <AnimatePresence>
      {aiResult !== null && (
        <Fragment>
          <motion.div
            className="mask"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.25 }}
            onClick={close}
            aria-hidden
          />
          <motion.div
            className="sheet"
            role="dialog"
            aria-label="团团的结果"
            initial={{ y: "102%" }}
            animate={{ y: 0 }}
            exit={{ y: "102%" }}
            transition={{ type: "spring", stiffness: 320, damping: 34 }}
          >
            <div className="grab" />
            <div className="row between" style={{ marginBottom: 10 }}>
              <div className="row" style={{ gap: 7 }}>
                <Icon name="ic-sparkle" size={20} style={{ stroke: "var(--peach)" }} />
                <div className="t16 b7">团团的结果</div>
              </div>
              <button type="button" className="iconbtn" aria-label="关闭" onClick={close}>
                <Icon name="ic-close" className="i18" style={{ stroke: "var(--ink2)" }} />
              </button>
            </div>
            <div className="ai-result-body">
              {aiResult.split("\n").map((line, i) => (
                <p key={i}>{line || " "}</p>
              ))}
            </div>
            <button
              type="button"
              className="btn sm"
              style={{ marginTop: 12, width: "100%" }}
              onClick={close}
            >
              知道了
            </button>
          </motion.div>
        </Fragment>
      )}
    </AnimatePresence>
  );
}
