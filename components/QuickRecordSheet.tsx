"use client";

import { Fragment } from "react";
import { AnimatePresence, motion } from "framer-motion";
import { useStore } from "@/lib/store";
import Icon from "./Icon";

function tint(color: string) {
  return {
    background: `var(--${color}S)`,
    color: `var(--${color})`,
    borderColor: `var(--${color})30`,
  } as React.CSSProperties;
}

export default function QuickRecordSheet() {
  const sheet = useStore((s) => s.sheet);
  const setSheet = useStore((s) => s.setSheet);
  const projects = useStore((s) => s.projects);
  const tags = useStore((s) => s.tags);
  const selectedSubId = useStore((s) => s.selectedSubId);
  const selectSub = useStore((s) => s.selectSub);
  const renameProject = useStore((s) => s.renameProject);
  const addTag = useStore((s) => s.addTag);
  const selectedTagIds = useStore((s) => s.selectedTagIds);
  const toggleTag = useStore((s) => s.toggleTag);
  const startRecording = useStore((s) => s.startRecording);
  const showToast = useStore((s) => s.showToast);
  const prompt = useStore((s) => s.prompt);

  const open = sheet === "start";

  const rename = async (id: string, name: string) => {
    const v = await prompt({ title: "重命名项目", defaultValue: name });
    if (v !== null) renameProject(id, v);
  };

  const addTagFlow = async () => {
    const n = await prompt({ title: "添加标签" });
    if (n) {
      addTag(n);
      showToast(`已添加标签「${n}」`);
    }
  };

  return (
    <AnimatePresence>
      {open && (
        <Fragment key="qr">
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
            aria-label="开始记录"
            initial={{ y: "102%" }}
            animate={{ y: 0 }}
            exit={{ y: "102%" }}
            transition={{ type: "spring", stiffness: 320, damping: 34 }}
          >
            <div className="grab" />
            <div className="row between" style={{ marginBottom: 4 }}>
              <div className="t17 b7">开始记录</div>
              <span className="t12 mut" style={{ color: "var(--ink3)" }}>
                轻点遮罩可关闭
              </span>
            </div>

            <div className="row between" style={{ alignItems: "center", margin: "10px 0 6px" }}>
              <span className="t12 mut">项目（单选 · 点铅笔编辑）</span>
              <span
                className="t11"
                style={{ color: "var(--peach)", fontWeight: 700, cursor: "pointer" }}
                onClick={() => showToast("管理项目（演示）")}
              >
                管理项目
              </span>
            </div>

            <div className="pg-wrap">
              {projects.map((p) => (
                <div key={p.id}>
                  <div
                    className="pg-parent"
                    style={tint(p.color)}
                    role="button"
                    tabIndex={0}
                    aria-label={`重命名项目 ${p.name}`}
                    onClick={() => rename(p.id, p.name)}
                    onKeyDown={(e) => {
                      if (e.key === "Enter" || e.key === " ") {
                        e.preventDefault();
                        rename(p.id, p.name);
                      }
                    }}
                  >
                    <span>{p.name}</span>
                    <Icon name="ic-edit" className="i12" />
                  </div>
                  <div className="pg-subs">
                    {p.subs.map((sub) => (
                      <button
                        key={sub.id}
                        type="button"
                        className={`pg-sub ${selectedSubId === sub.id ? "on" : ""}`}
                        style={selectedSubId === sub.id ? undefined : tint(p.color)}
                        onClick={() => selectSub(sub.id)}
                      >
                        <span>{sub.name}</span>
                        {sub.more && <Icon name="ic-right" className="i10" />}
                      </button>
                    ))}
                  </div>
                </div>
              ))}
            </div>

            <div className="row between" style={{ alignItems: "center", margin: "14px 0 7px" }}>
              <span className="t12 mut">标签（可多选）</span>
              <button type="button" className="iconbtn" style={{ margin: "-7px" }} aria-label="添加标签" onClick={addTagFlow}>
                <Icon name="ic-edit" className="i15" style={{ stroke: "var(--peach)" }} />
              </button>
            </div>
            <div className="tg-wrap">
              {tags.map((t) => (
                <button
                  key={t.id}
                  type="button"
                  className={`tg ${selectedTagIds.includes(t.id) ? "on" : ""}`}
                  onClick={() => toggleTag(t.id)}
                >
                  {t.name}
                </button>
              ))}
            </div>

            <div className="t12 mut" style={{ margin: "14px 0 4px" }}>
              备注（可选）
            </div>
            <input className="input" placeholder="例如：写第 3 章" />

            <div className="row" style={{ gap: 9, marginTop: 14 }}>
              <button type="button" className="btn sm ghost" style={{ flex: 1 }} onClick={() => setSheet(null)}>
                取消
              </button>
              <button type="button" className="btn sm" style={{ flex: 1.3 }} onClick={() => startRecording()}>
                开始
              </button>
            </div>
          </motion.div>
        </Fragment>
      )}
    </AnimatePresence>
  );
}
