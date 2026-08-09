"use client";

import { useStore } from "@/lib/store";
import Icon from "@/components/Icon";

const CAT_COLOR: Record<string, [string, string]> = {
  复盘: ["#6E5FA8", "#F1EBFB"],
  风险: ["#C0533B", "#FBEDE9"],
  计划: ["#B5643C", "#FCF1EA"],
  提醒: ["#5E8C6A", "#EEF4EF"],
  亮点: ["#B5962F", "#FBF6E6"],
};
const CATS = ["复盘", "风险", "计划", "提醒", "亮点"];

export default function MemoPage() {
  const memos = useStore((s) => s.memos);
  const memoFilter = useStore((s) => s.memoFilter);
  const setMemoFilter = useStore((s) => s.setMemoFilter);
  const addMemo = useStore((s) => s.addMemo);
  const updateMemo = useStore((s) => s.updateMemo);
  const deleteMemo = useStore((s) => s.deleteMemo);
  const toggleMemoPin = useStore((s) => s.toggleMemoPin);
  const showToast = useStore((s) => s.showToast);
  const prompt = useStore((s) => s.prompt);
  const confirm = useStore((s) => s.confirm);

  const visible = (cat: string) => memoFilter === "all" || memoFilter === cat;

  const newMemo = async () => {
    const cat = await prompt({ title: "分类（复盘/风险/计划/提醒/亮点）", defaultValue: "计划" });
    if (!cat) return;
    const title = await prompt({ title: "标题" });
    if (!title) return;
    const text = (await prompt({ title: "内容（一行）" })) || "（无内容）";
    addMemo({
      cat,
      date: "今天",
      title,
      body: [{ type: "normal", text }],
      link: "",
      pinned: false,
    });
    showToast("已新建备忘录");
  };

  return (
    <div style={{ paddingBottom: 8 }}>
      <div className="row between" style={{ margin: "4px 16px 10px", alignItems: "center" }}>
        <div className="t17 b7">备忘录</div>
        <button
          type="button"
          className="btn sm soft"
          style={{ display: "flex", alignItems: "center", gap: 5, width: "auto", padding: "0 12px" }}
          onClick={newMemo}
        >
          <Icon name="ic-edit" className="i15" style={{ stroke: "var(--peach)" }} />
          <span>写一条</span>
        </button>
      </div>

      {/* 紧迫提醒 */}
      <div className="memo-urgent">
        <Icon name="ic-flag" className="i18" style={{ stroke: "#fff" }} />
        <div style={{ flex: 1 }}>
          <div className="row between">
            <div className="t13 b7" style={{ color: "#fff" }}>
              ⏰ 紧迫 · 资料分析理论 8/8 前必须完成
            </div>
            <span className="t12" style={{ color: "#FFE3D6" }}>剩 1 天</span>
          </div>
          <div className="t11" style={{ marginTop: 3, color: "#FCE0D5" }}>
            再不做将顺延「判断推理 8/10」节点，并吃掉 8/15 休息日。
          </div>
        </div>
      </div>

      {/* 筛选 */}
      <div className="row" style={{ gap: 7, margin: "0 14px 12px", flexWrap: "wrap" }}>
        {["all", ...CATS].map((c) => (
          <button
            key={c}
            type="button"
            className={`chip memo-chip ${memoFilter === c ? "on" : ""}`}
            data-cat={c}
            onClick={() => setMemoFilter(c)}
          >
            {c === "all" ? "全部" : c}
          </button>
        ))}
      </div>

      {/* 列表 */}
      <div className="memo-list">
        {CATS.filter(visible).map((cat) => {
          const items = memos.filter((m) => m.cat === cat);
          if (items.length === 0) return null;
          const [fg, bg] = CAT_COLOR[cat];
          return (
            <div key={cat}>
              <div className="memo-sec-h">
                <span className="memo-dot" style={{ background: fg }} />
                {cat} <span className="memo-cnt">{items.length}</span>
              </div>
              {items.map((m) => (
                <div key={m.id} className="memo-card" data-cat={cat} style={{ borderLeft: `4px solid ${fg}` }}>
                  <div className="memo-top">
                    <span className="memo-cat" style={{ background: bg, color: fg }}>{m.cat}</span>
                    <span className="memo-date num">{m.date}</span>
                  </div>
                  <div className="memo-title">{m.title}</div>
                  <div className="memo-body">
                    <div className="ml">
                      {m.body.map((l, i) => (
                        <div key={i} className={`ml-i ${l.type === "normal" ? "" : l.type}`}>
                          {l.text}
                        </div>
                      ))}
                    </div>
                  </div>
                  <div className="memo-foot">
                    <span className="memo-link">🔗 {m.link || "我的备忘录"}</span>
                    <div className="memo-acts">
                      <button
                        type="button"
                        className="iconbtn"
                        aria-label="编辑标题"
                        onClick={async () => {
                          const t = await prompt({ title: "编辑标题", defaultValue: m.title });
                          if (t !== null) {
                            updateMemo(m.id, { title: t });
                            showToast("已更新");
                          }
                        }}
                      >
                        <Icon name="ic-edit" className="i15" style={{ stroke: "var(--ink3)" }} />
                      </button>
                      <button
                        type="button"
                        className="iconbtn"
                        aria-label="删除"
                        onClick={async () => {
                          if (await confirm({ title: `删除「${m.title}」？`, confirmText: "删除", cancelText: "取消" })) {
                            deleteMemo(m.id);
                            showToast("已删除");
                          }
                        }}
                      >
                        <Icon name="ic-trash" className="i15" style={{ stroke: "var(--ink3)" }} />
                      </button>
                      <button
                        type="button"
                        className="iconbtn"
                        aria-label="置顶"
                        onClick={() => toggleMemoPin(m.id)}
                      >
                        <Icon
                          name="ic-pin"
                          className="i15"
                          style={{ stroke: m.pinned ? "var(--peach)" : "var(--ink3)" }}
                        />
                      </button>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          );
        })}
      </div>
    </div>
  );
}
