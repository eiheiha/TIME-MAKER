"use client";

import { Fragment, useState } from "react";
import { AnimatePresence, motion } from "framer-motion";
import { useStore } from "@/lib/store";
import Icon from "./Icon";
import TuanTuan from "./TuanTuan";

export default function AISheet() {
  const sheet = useStore((s) => s.sheet);
  const setSheet = useStore((s) => s.setSheet);
  const aiEntries = useStore((s) => s.aiEntries);
  const aiMessages = useStore((s) => s.aiMessages);
  const aiUploaded = useStore((s) => s.aiUploaded);
  const aiAttachment = useStore((s) => s.aiAttachment);
  const uploadAIFile = useStore((s) => s.uploadAIFile);
  const removeAIAttachment = useStore((s) => s.removeAIAttachment);
  const toggleAIEntry = useStore((s) => s.toggleAIEntry);
  const addAIChat = useStore((s) => s.addAIChat);
  const addAIPlan = useStore((s) => s.addAIPlan);

  const open = sheet === "ai";
  const [asType, setAsType] = useState<"计划" | "实际">("计划");
  const [dateChip, setDateChip] = useState<"今天" | "未来" | "过去">("今天");
  const [draft, setDraft] = useState("");

  const checkedCount = aiEntries.filter((e) => e.checked).length;

  const keyActivate = (fn: () => void) => ({
    role: "button" as const,
    tabIndex: 0,
    onKeyDown: (e: React.KeyboardEvent) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        fn();
      }
    },
  });

  return (
    <AnimatePresence>
      {open && (
        <Fragment key="ai">
          <motion.div
            className="mask"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.25 }}
            onClick={() => setSheet(null)}
            aria-hidden
          />
          <motion.div
            className="sheet"
            role="dialog"
            aria-label="跟 AI 说一句话"
            initial={{ y: "102%" }}
            animate={{ y: 0 }}
            exit={{ y: "102%" }}
            transition={{ type: "spring", stiffness: 320, damping: 34 }}
          >
            <div className="grab" />
            <div className="row between" style={{ marginBottom: 10 }}>
              <div className="row" style={{ gap: 7 }}>
                <Icon name="ic-sparkle" size={20} style={{ stroke: "var(--peach)" }} />
                <div className="t16 b7">跟 AI 说一句话</div>
              </div>
              <span className="t12 mut3">轻点遮罩关闭</span>
            </div>

            <div className="row" style={{ gap: 9, marginBottom: 9, alignItems: "center" }}>
              <span className="t12 mut" style={{ width: 40, flex: "none" }}>
                加为
              </span>
              <div className="seg" style={{ flex: 1 }}>
                <div
                  className={asType === "计划" ? "seg-on" : ""}
                  {...keyActivate(() => setAsType("计划"))}
                  onClick={() => setAsType("计划")}
                >
                  计划
                </div>
                <div
                  className={asType === "实际" ? "seg-on" : ""}
                  {...keyActivate(() => setAsType("实际"))}
                  onClick={() => setAsType("实际")}
                >
                  实际
                </div>
              </div>
            </div>

            <div className="row" style={{ gap: 9, marginBottom: 7, alignItems: "center" }}>
              <span className="t12 mut" style={{ width: 40, flex: "none" }}>
                日期
              </span>
              <div className="row" style={{ gap: 6, flex: 1 }}>
                {(["今天", "未来", "过去"] as const).map((c) => (
                  <button
                    key={c}
                    type="button"
                    className={`chip ${dateChip === c ? "on" : ""}`}
                    onClick={() => setDateChip(c)}
                  >
                    {c === "今天" ? "今天 8/8" : c + "某天"}
                  </button>
                ))}
              </div>
            </div>
            <input className="input" placeholder="指定日期（选未来/过去时填写，如 2026-08-10）" />

            <button type="button" className="upzone" style={{ marginTop: 10, width: "100%", textAlign: "left" }} onClick={() => uploadAIFile("我的考公计划.docx")}>
              <Icon name="ic-book" className="i18" style={{ stroke: "var(--peach)" }} />
              <div style={{ flex: 1 }}>
                <div className="t13">上传你的计划文件 / 图片</div>
                <div className="t11">
                  团团读取后自动识别各科老师、课时长、时间节点 → 生成参考方案
                </div>
              </div>
              <Icon name="ic-right" className="i16" style={{ stroke: "var(--ink3)" }} />
            </button>

            {aiUploaded && aiAttachment && (
              <div className="att">
                <Icon name="ic-book" className="i18" style={{ stroke: "var(--peach)" }} />
                <div style={{ flex: 1 }}>
                  <div className="nm">{aiAttachment.name}</div>
                  <div className="sub">{aiAttachment.sub}</div>
                </div>
                <button type="button" className="ok" onClick={removeAIAttachment}>
                  ✕ 移除
                </button>
              </div>
            )}

            <div className="chat">
              {aiMessages.map((m) => (
                <div key={m.id} className={`bubble ${m.role}`}>
                  {m.role === "ai" && <TuanTuan name="tt-hello" size={22} />}
                  <div className="t12" style={{ lineHeight: 1.5 }}>
                    {m.text}
                  </div>
                </div>
              ))}
            </div>

            <div className="list" style={{ borderTop: "1px solid var(--line)", marginTop: 4 }}>
              {aiEntries.map((e) => (
                <div className="li" key={e.id}>
                  <button
                    type="button"
                    className={`rad ${e.checked ? "on" : ""}`}
                    aria-label={e.checked ? "取消选择" : "选择"}
                    onClick={() => toggleAIEntry(e.id)}
                  />
                  <div style={{ flex: 1 }}>
                    <div className="t11 b6 num">{e.time}</div>
                    <div className="t12" style={{ marginTop: 1 }}>
                      {e.label}
                    </div>
                  </div>
                  <Icon
                    name="ic-check"
                    className="i16"
                    style={{ stroke: e.checked ? "var(--sage)" : "var(--ink3)" }}
                  />
                </div>
              ))}
            </div>

            <div className="row" style={{ gap: 8, marginTop: 12 }}>
              <input
                className="input"
                placeholder="再跟团团说说想安排什么…"
                value={draft}
                onChange={(e) => setDraft(e.target.value)}
              />
              <button
                type="button"
                className="sendbtn"
                aria-label="发送"
                onClick={() => {
                  if (draft.trim()) {
                    addAIChat(draft.trim());
                    setDraft("");
                  }
                }}
              >
                <Icon name="ic-sparkle" className="i18" style={{ stroke: "#fff" }} />
              </button>
            </div>

            <div className="row" style={{ gap: 9, marginTop: 13 }}>
              <button type="button" className="btn sm ghost" style={{ flex: 1 }} onClick={() => setSheet(null)}>
                再改改
              </button>
              <button type="button" className="btn sm" style={{ flex: 1.4 }} onClick={() => addAIPlan()}>
                添加 {checkedCount} 条
              </button>
            </div>
          </motion.div>
        </Fragment>
      )}
    </AnimatePresence>
  );
}
