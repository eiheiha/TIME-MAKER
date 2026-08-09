"use client";

import { Fragment, useEffect, useRef, useState } from "react";
import { AnimatePresence, motion } from "framer-motion";
import { useStore } from "@/lib/store";
import type { ColorKey } from "@/lib/types";
import { AI_PROVIDERS } from "@/lib/ai-models";
import Icon from "./Icon";

const COLORS: ColorKey[] = ["peach", "lilac", "butter", "sage", "rose", "brown", "clay"];

export default function MeSheet() {
  const meSheet = useStore((s) => s.meSheet);
  const close = useStore((s) => s.closeMeSheet);
  const tags = useStore((s) => s.tags);
  const addTag = useStore((s) => s.addTag);
  const removeTag = useStore((s) => s.removeTag);
  const settings = useStore((s) => s.settings);
  const setSettings = useStore((s) => s.setSettings);
  const reference = useStore((s) => s.reference);
  const addReference = useStore((s) => s.addReference);
  const removeReference = useStore((s) => s.removeReference);
  const ai = useStore((s) => s.ai);
  const setAIProvider = useStore((s) => s.setAIProvider);
  const setAIKey = useStore((s) => s.setAIKey);
  const setAIMode = useStore((s) => s.setAIMode);
  const exportData = useStore((s) => s.exportData);
  const importData = useStore((s) => s.importData);
  const showToast = useStore((s) => s.showToast);
  const prompt = useStore((s) => s.prompt);

  const fileRef = useRef<HTMLInputElement>(null);
  const [tagDraft, setTagDraft] = useState("");
  const [keyDraft, setKeyDraft] = useState(ai.key);
  const [feed, setFeed] = useState("");
  const [impMsg, setImpMsg] = useState("");

  // 同步主题到 <html data-theme>
  useEffect(() => {
    document.documentElement.dataset.theme = settings.theme || "默认";
  }, [settings.theme]);

  useEffect(() => {
    if (meSheet === "ai") setKeyDraft(ai.key);
  }, [meSheet, ai.key]);

  const title =
    meSheet === "ai"
      ? "AI 模块 · 自备 API"
      : meSheet === "数据备份"
      ? "数据备份与恢复"
      : meSheet === "项目/标签"
      ? "项目 / 标签"
      : meSheet === "提醒设置"
      ? "提醒设置"
      : meSheet === "外观主题"
      ? "外观主题"
      : meSheet === "分类管理"
      ? "分类管理（参考方案）"
      : meSheet === "关于"
      ? "关于 时间创作家"
      : meSheet === "帮助手册"
      ? "帮助手册"
      : meSheet === "意见反馈"
      ? "意见反馈"
      : "";

  const doExport = () => {
    const json = exportData();
    const blob = new Blob([json], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "timemaker-backup.json";
    document.body.appendChild(a);
    a.click();
    // 给浏览器留出发起下载的时间，再清理 DOM 和 blob URL
    setTimeout(() => {
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
    }, 200);
    showToast("已导出备份 JSON");
  };

  const onImportFile = async (file: File) => {
    const text = await file.text();
    const r = importData(text);
    if (r.ok) {
      setImpMsg("恢复成功 ✅");
      showToast("已从备份恢复");
    } else {
      setImpMsg("恢复失败：" + (r.error || "未知错误"));
      showToast("恢复失败");
    }
  };

  return (
    <AnimatePresence>
      {meSheet !== null && (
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
            aria-label={title}
            initial={{ y: "102%" }}
            animate={{ y: 0 }}
            exit={{ y: "102%" }}
            transition={{ type: "spring", stiffness: 320, damping: 34 }}
          >
            <div className="grab" />
            <div className="row between" style={{ marginBottom: 10 }}>
              <div className="t16 b7">{title}</div>
              <button type="button" className="iconbtn" aria-label="关闭" onClick={close}>
                <Icon name="ic-close" className="i18" style={{ stroke: "var(--ink2)" }} />
              </button>
            </div>

            <div className="me-sheet-body">
              {/* AI 模块 */}
              {meSheet === "ai" && (
                <>
                  <div className="t12 mut3" style={{ marginBottom: 10 }}>
                    粘贴你自己的 API Key，团团才能真去联网查资料、生成计划。Key 仅存本机，不经我们服务器。
                  </div>
                  <div className="t12 b6" style={{ marginBottom: 6 }}>服务商</div>
                  <div className="row" style={{ gap: 8, marginBottom: 12, flexWrap: "wrap" }}>
                    {AI_PROVIDERS.map((p) => (
                      <button
                        key={p.id}
                        type="button"
                        className={`chip ${ai.provider === p.id ? "on" : ""}`}
                        onClick={() => setAIProvider(p.id)}
                      >
                        {p.label}
                      </button>
                    ))}
                  </div>
                  <div className="t11 mut3" style={{ marginBottom: 6 }}>
                    {AI_PROVIDERS.find((p) => p.id === ai.provider)?.hint}
                  </div>
                  <input
                    className="input"
                    placeholder="粘贴 API Key（sk- 开头）"
                    value={keyDraft}
                    onChange={(e) => setKeyDraft(e.target.value)}
                    style={{ marginBottom: 12 }}
                  />
                  <div className="row" style={{ gap: 9 }}>
                    <button
                      type="button"
                      className="btn sm ghost"
                      style={{ flex: 1 }}
                      onClick={() => {
                        setAIKey("");
                        setKeyDraft("");
                        setAIMode("demo");
                        showToast("已切换为演示模式");
                      }}
                    >
                      清除（演示）
                    </button>
                    <button
                      type="button"
                      className="btn sm"
                      style={{ flex: 1.4 }}
                      onClick={() => {
                        setAIKey(keyDraft.trim());
                        setAIMode(keyDraft.trim() ? "own" : "demo");
                        showToast(keyDraft.trim() ? "已保存 Key · 自备 API 已启用" : "已切换为演示模式");
                        close();
                      }}
                    >
                      保存
                    </button>
                  </div>
                </>
              )}

              {/* 数据备份 */}
              {meSheet === "数据备份" && (
                <>
                  <div className="t12 mut3" style={{ marginBottom: 12 }}>
                    数据全部存在本机。换设备或清缓存前，务必导出备份；也可从备份文件恢复。
                  </div>
                  <div className="row" style={{ gap: 9 }}>
                    <button type="button" className="btn sm" style={{ flex: 1 }} onClick={doExport}>
                      <span style={{ display: "inline-flex", alignItems: "center", gap: 6 }}>
                        <Icon name="ic-export" className="i16" style={{ stroke: "#fff" }} /> 导出
                      </span>
                    </button>
                    <button
                      type="button"
                      className="btn sm ghost"
                      style={{ flex: 1 }}
                      onClick={() => fileRef.current?.click()}
                    >
                      <span style={{ display: "inline-flex", alignItems: "center", gap: 6 }}>
                        <Icon name="ic-book" className="i16" style={{ stroke: "var(--peach)" }} /> 导入
                      </span>
                    </button>
                  </div>
                  <input
                    ref={fileRef}
                    type="file"
                    accept="application/json"
                    style={{ display: "none" }}
                    onChange={(e) => {
                      const f = e.target.files?.[0];
                      if (f) onImportFile(f);
                      e.target.value = "";
                    }}
                  />
                  {impMsg && <div className="t12 mut3" style={{ marginTop: 10 }}>{impMsg}</div>}
                </>
              )}

              {/* 项目 / 标签 */}
              {meSheet === "项目/标签" && (
                <>
                  <div className="t12 mut3" style={{ marginBottom: 10 }}>
                    管理你的标签，记录时可快速打标（如 #上午 #专注 #冲刺）。
                  </div>
                  <div className="row" style={{ gap: 8, marginBottom: 10 }}>
                    <input
                      className="input"
                      placeholder="新标签名"
                      value={tagDraft}
                      onChange={(e) => setTagDraft(e.target.value)}
                      style={{ flex: 1 }}
                    />
                    <button
                      type="button"
                      className="btn sm"
                      onClick={() => {
                        if (tagDraft.trim()) {
                          addTag(tagDraft.trim());
                          setTagDraft("");
                        }
                      }}
                    >
                      添加
                    </button>
                  </div>
                  <div className="row" style={{ gap: 8, flexWrap: "wrap" }}>
                    {tags.map((t) => (
                      <span key={t.id} className="tag-pill">
                        <span># {t.name}</span>
                        <button
                          type="button"
                          className="tag-x"
                          aria-label={`删除 ${t.name}`}
                          onClick={() => removeTag(t.id)}
                        >
                          ✕
                        </button>
                      </span>
                    ))}
                  </div>
                </>
              )}

              {/* 提醒设置 */}
              {meSheet === "提醒设置" && (
                <>
                  <div className="row between" style={{ padding: "10px 0" }}>
                    <div className="t14 b7">开启提醒</div>
                    <button
                      type="button"
                      className={`switch ${settings.reminderEnabled ? "on" : ""}`}
                      aria-label="开启提醒"
                      onClick={() => setSettings({ reminderEnabled: !settings.reminderEnabled })}
                    />
                  </div>
                  <div className="t12 mut3" style={{ margin: "4px 0 8px" }}>提醒强度</div>
                  <div className="row" style={{ gap: 8 }}>
                    {["弱", "标准", "强"].map((lv) => (
                      <button
                        key={lv}
                        type="button"
                        className={`chip ${settings.reminderLevel === lv ? "on" : ""}`}
                        onClick={() => setSettings({ reminderLevel: lv })}
                      >
                        {lv}
                      </button>
                    ))}
                  </div>
                  <div className="t11 mut3" style={{ marginTop: 12 }}>
                    说明：当前为本地演示，提醒逻辑随后续版本接入系统通知。
                  </div>
                </>
              )}

              {/* 外观主题 */}
              {meSheet === "外观主题" && (
                <>
                  <div className="t12 mut3" style={{ marginBottom: 10 }}>
                    选择界面主题（深色仍在打磨中，浅色已完整适配）。
                  </div>
                  <div className="row" style={{ gap: 8 }}>
                    {[
                      { k: "默认", ic: "ic-sun" },
                      { k: "浅色", ic: "ic-sun" },
                      { k: "深色", ic: "ic-moon" },
                    ].map((t) => (
                      <button
                        key={t.k}
                        type="button"
                        className={`theme-opt ${settings.theme === t.k ? "on" : ""}`}
                        onClick={() => setSettings({ theme: t.k })}
                      >
                        <Icon name={t.ic} className="i18" style={{ stroke: "var(--ink2)" }} />
                        <span>{t.k}</span>
                      </button>
                    ))}
                  </div>
                </>
              )}

              {/* 分类管理（参考方案） */}
              {meSheet === "分类管理" && (
                <>
                  <div className="t12 mut3" style={{ marginBottom: 10 }}>
                    管理考公各科参考方案。删除会同步从计划生成逻辑移除。
                  </div>
                  <div className="me-sheet-list">
                    {reference.map((r) => (
                      <div key={r.id} className="li">
                        <div style={{ flex: 1 }}>
                          <div className="t13 b7">{r.name}</div>
                          <div className="t11 mut3" style={{ marginTop: 2 }}>{r.course}</div>
                        </div>
                        <button
                          type="button"
                          className="iconbtn"
                          aria-label={`删除 ${r.name}`}
                          onClick={() => removeReference(r.id)}
                        >
                          <Icon name="ic-trash" className="i16" style={{ stroke: "var(--clay)" }} />
                        </button>
                      </div>
                    ))}
                  </div>
                  <button
                    type="button"
                    className="btn sm ghost"
                    style={{ marginTop: 10, width: "100%" }}
                    onClick={async () => {
                      const nm = await prompt({ title: "新增科目名", placeholder: "如：常识/政治" });
                      if (nm && nm.trim()) {
                        addReference({
                          name: nm.trim(),
                          course: "待补充",
                          durationPerLesson: "",
                          total: "",
                          dailyQuota: "",
                          bank: "",
                          color: COLORS[reference.length % COLORS.length],
                        });
                        showToast("已添加科目");
                      }
                    }}
                  >
                    <span style={{ display: "inline-flex", alignItems: "center", gap: 6 }}>
                      <Icon name="ic-plus" className="i15" style={{ stroke: "var(--peach)" }} /> 添加科目
                    </span>
                  </button>
                </>
              )}

              {/* 关于 */}
              {meSheet === "关于" && (
                <div className="t13" style={{ lineHeight: 1.7 }}>
                  <p><b>时间创作家 · 时间日志</b></p>
                  <p className="mut3">版本 1.0.0 · TIME MAKER</p>
                  <p style={{ marginTop: 8 }}>你的时间规划搭子「团团」。数据全部存于本机，不上传服务器。</p>
                  <p className="mut3" style={{ marginTop: 8 }}>考公（国考 / 广东省考 / 陕西省考）三线条线规划助手。</p>
                </div>
              )}

              {/* 帮助手册 */}
              {meSheet === "帮助手册" && (
                <div className="t13" style={{ lineHeight: 1.7 }}>
                  <p>· 首页底部「＋记一笔」开始计时，记录自动进入时间轴。</p>
                  <p>· 「计划」一句话启动考公规划，团团自动排大小节点与每日计划。</p>
                  <p>· 「统计」按日/周/月/年看各科目时长分布。</p>
                  <p>· 「我的 → AI 模块」粘贴自备 Key，团团可联网查资料、真生成计划。</p>
                </div>
              )}

              {/* 意见反馈 */}
              {meSheet === "意见反馈" && (
                <>
                  <div className="t12 mut3" style={{ marginBottom: 8 }}>
                    说说你的想法（演示：仅本机提示，未上传）。
                  </div>
                  <textarea
                    className="review-editor"
                    placeholder="哪里不好用、想要什么功能…"
                    value={feed}
                    onChange={(e) => setFeed(e.target.value)}
                  />
                  <button
                    type="button"
                    className="btn sm"
                    style={{ marginTop: 10, width: "100%" }}
                    onClick={() => {
                      if (feed.trim()) {
                        showToast("已收到反馈，谢谢～");
                        setFeed("");
                      }
                    }}
                  >
                    提交反馈
                  </button>
                </>
              )}
            </div>

            <button type="button" className="btn sm soft" style={{ marginTop: 12, width: "100%" }} onClick={close}>
              关闭
            </button>
          </motion.div>
        </Fragment>
      )}
    </AnimatePresence>
  );
}
