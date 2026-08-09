"use client";

import { Fragment, useEffect, useState } from "react";
import { AnimatePresence, motion } from "framer-motion";
import { useStore } from "@/lib/store";

export default function DialogHost() {
  const dialog = useStore((s) => s.dialog);
  const closeDialog = useStore((s) => s.closeDialog);
  const [value, setValue] = useState("");

  useEffect(() => {
    if (dialog.open) setValue(dialog.defaultValue ?? "");
  }, [dialog.open, dialog.defaultValue]);

  const onConfirm = () => closeDialog(dialog.type === "confirm" ? "ok" : value);

  return (
    <AnimatePresence>
      {dialog.open && (
        <Fragment key="dlg">
          <motion.div
            className="mask show"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.25 }}
            onClick={() => closeDialog(null)}
            aria-hidden
          />
          <motion.div
            className="sheet show"
            role="dialog"
            aria-modal="true"
            aria-label={dialog.title}
            initial={{ y: "102%" }}
            animate={{ y: 0 }}
            exit={{ y: "102%" }}
            transition={{ type: "spring", stiffness: 320, damping: 34 }}
          >
            <div className="grab" />
            <div className="t16 b7" style={{ marginBottom: 12 }}>
              {dialog.title}
            </div>
            {dialog.type === "prompt" && (
              <input
                className="input"
                autoFocus
                value={value}
                placeholder={dialog.placeholder}
                onChange={(e) => setValue(e.target.value)}
                onKeyDown={(e) => {
                  if (e.key === "Enter") onConfirm();
                }}
              />
            )}
            <div className="row" style={{ gap: 9, marginTop: 14 }}>
              <button
                type="button"
                className="btn sm ghost"
                style={{ flex: 1 }}
                onClick={() => closeDialog(null)}
              >
                {dialog.cancelText}
              </button>
              <button
                type="button"
                className="btn sm"
                style={{ flex: 1.3 }}
                onClick={onConfirm}
              >
                {dialog.confirmText}
              </button>
            </div>
          </motion.div>
        </Fragment>
      )}
    </AnimatePresence>
  );
}
