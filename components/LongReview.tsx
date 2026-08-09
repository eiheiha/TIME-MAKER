"use client";

import { Fragment, useEffect, useState } from "react";
import { AnimatePresence, motion } from "framer-motion";
import { useStore } from "@/lib/store";
import Icon from "./Icon";

export default function LongReview() {
  const reviewOpen = useStore((s) => s.reviewOpen);
  const blocks = useStore((s) => s.blocks);
  const close = useStore((s) => s.closeReview);
  const save = useStore((s) => s.saveReview);

  const block = blocks.find((b) => b.id === reviewOpen);
  const [text, setText] = useState("");

  useEffect(() => {
    if (reviewOpen) setText(block?.review ?? "");
  }, [reviewOpen, block?.review]);

  return (
    <AnimatePresence>
      {reviewOpen !== null && (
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
            aria-label="写长复盘"
            initial={{ y: "102%" }}
            animate={{ y: 0 }}
            exit={{ y: "102%" }}
            transition={{ type: "spring", stiffness: 320, damping: 34 }}
          >
            <div className="grab" />
            <div className="row between" style={{ marginBottom: 10 }}>
              <div className="row" style={{ gap: 7 }}>
                <Icon name="ic-txt" size={20} style={{ stroke: "var(--peach)" }} />
                <div className="t16 b7">写长复盘</div>
              </div>
              <button type="button" className="iconbtn" aria-label="关闭" onClick={close}>
                <Icon name="ic-close" className="i18" style={{ stroke: "var(--ink2)" }} />
              </button>
            </div>
            <div className="t12 mut3" style={{ marginBottom: 8 }}>
              {block ? block.label.split(" · ")[0] : "记录"} · 自由写你的复盘、感悟、下一步
            </div>
            <textarea
              className="review-editor"
              placeholder="例如：今天这节卡在数推的通项，明天重刷第 3 讲；状态比昨天稳，保持。"
              value={text}
              onChange={(e) => setText(e.target.value)}
            />
            <div className="row" style={{ gap: 9, marginTop: 12 }}>
              <button type="button" className="btn sm ghost" style={{ flex: 1 }} onClick={close}>
                取消
              </button>
              <button
                type="button"
                className="btn sm"
                style={{ flex: 1.4 }}
                onClick={() => {
                  if (reviewOpen !== null) save(reviewOpen, text.trim());
                }}
              >
                保存复盘
              </button>
            </div>
          </motion.div>
        </Fragment>
      )}
    </AnimatePresence>
  );
}
