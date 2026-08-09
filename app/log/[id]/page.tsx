"use client";

import { useParams, useRouter } from "next/navigation";
import { useStore } from "@/lib/store";
import Icon from "@/components/Icon";

export default function LogDetailPage() {
  const params = useParams();
  const id = params ? String(params.id) : "";
  const router = useRouter();
  const blocks = useStore((s) => s.blocks);
  const toggleBlockDone = useStore((s) => s.toggleBlockDone);
  const showToast = useStore((s) => s.showToast);
  const openReview = useStore((s) => s.openReview);

  const block = blocks.find((b) => b.id === id);

  return (
    <div style={{ paddingBottom: 8 }}>
      <div className="nav" style={{ display: "flex", alignItems: "center", gap: 10, margin: "4px 14px 10px" }}>
        <button type="button" className="iconbtn" style={{ margin: "-7px" }} aria-label="返回" onClick={() => router.push("/")}>
          <Icon name="ic-back" className="i22" style={{ stroke: "var(--ink2)" }} />
        </button>
        <div className="t15 b7">记录详情</div>
      </div>

      <div className="c tint-p" style={{ margin: "0 14px 12px", padding: "13px 15px" }}>
        <div className="row between">
          <div className="row" style={{ gap: 7, alignItems: "center" }}>
            <span style={{ width: 9, height: 9, borderRadius: "50%", background: "var(--peach)", flex: "none" }} />
            <div className="t15 b7">{block ? block.label.split(" · ")[0] : "记录"}</div>
          </div>
          <span className="chip on">项目</span>
        </div>
        <div className="row" style={{ gap: 14, marginTop: 9 }}>
          <div className="t12 mut">⏱ {block ? block.time : "—"}</div>
          <div className="t12 mut">
            时长 <b className="num" style={{ color: "var(--ink)" }}>1h25m</b>
          </div>
        </div>
        <div className="row" style={{ gap: 6, marginTop: 8 }}>
          <span className="chip">#上午</span>
          <span className="chip">#专注</span>
        </div>
        <div className="t12 mut" style={{ marginTop: 8 }}>备注：写第 3 章初稿</div>
      </div>

      <div className="sec">
        <h3>自定义补充</h3>
        <Icon name="ic-right" className="i18" style={{ stroke: "var(--ink3)" }} />
      </div>

      {[
        ["产出结果", "完成第 3 章初稿，约 1800 字，结构比昨天顺。", ""],
        ["遇到的问题", "中段卡壳，参考资料不够，临时查了 20 分钟。", ""],
        ["情绪状态", "", "rose", "平静｜专注"],
        ["下一步行动", "明天补案例，再润色开头两段。", ""],
      ].map(([k, v, col, vh]) => {
        const cls = col ? ` tint-${col}` : "";
        return (
          <div key={k} className={`c sm${cls}`} style={{ margin: "0 14px 9px", padding: "11px 13px" }}>
            <div className="t12 b6" style={{ color: "var(--ink2)" }}>{k}</div>
            {vh ? (
              <div className="row" style={{ gap: 7, flexWrap: "wrap", marginTop: 5 }}>
                {vh.split("｜").map((t, i) => (
                  <span key={i} className={`chip ${col === "rose" ? "r" : "p"}`}>{t}</span>
                ))}
              </div>
            ) : (
              <div className="t13" style={{ marginTop: 5, lineHeight: 1.55 }}>{v}</div>
            )}
          </div>
        );
      })}

      <div
        className="c tint-s sm"
        style={{ margin: "0 14px 11px", display: "flex", gap: 9, alignItems: "center", padding: "10px 12px" }}
      >
        <span className="mk2">
          <Icon name="ic-leaf" className="i14" style={{ stroke: "var(--sage)", fill: "var(--sageS)" }} />
        </span>
        <div className="t11" style={{ lineHeight: 1.5 }}>
          这条记录已挂载自定义补充 · 时间轴会点亮小叶子标记
        </div>
      </div>

      <button
        type="button"
        className="btn sm soft"
        style={{ margin: "0 14px 11px", width: "auto" }}
        onClick={() => block && openReview(block.id)}
      >
        写长复盘 →
      </button>
      <button
        type="button"
        className="btn"
        style={{ margin: "4px 14px 14px" }}
        onClick={() => {
          if (block) toggleBlockDone(block.id);
          showToast("已完成");
          router.push("/");
        }}
      >
        完成
      </button>
    </div>
  );
}
