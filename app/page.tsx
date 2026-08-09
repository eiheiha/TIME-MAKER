"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { useStore } from "@/lib/store";
import Icon from "@/components/Icon";
import TuanTuan from "@/components/TuanTuan";

const WEEK = ["周日", "周一", "周二", "周三", "周四", "周五", "周六"];

function dateLabel(): string {
  const d = new Date();
  return `今天 · ${d.getMonth() + 1}月${d.getDate()}日 ${WEEK[d.getDay()]}`;
}

export default function HomePage() {
  const router = useRouter();
  const blocks = useStore((s) => s.blocks);
  const setSheet = useStore((s) => s.setSheet);
  const toggleBlockDone = useStore((s) => s.toggleBlockDone);

  const [today, setToday] = useState("今天");
  useEffect(() => setToday(dateLabel()), []);

  const plan = blocks.filter((b) => b.kind === "plan");
  const actual = blocks.filter((b) => b.kind === "actual");
  const doneCount = actual.filter((b) => b.done).length;

  return (
    <div style={{ paddingBottom: 8 }}>
      {/* 日期 + 概览 */}
      <div className="c" style={{ margin: "0 14px 12px", padding: "14px 15px" }}>
        <div className="row between">
          <div>
            <div className="t20 b7">{today}</div>
            <div className="t11 mut3" style={{ marginTop: 3 }}>
              农历六月廿五 · 2026 第 32 周
            </div>
          </div>
          <span className="chip p">专注日</span>
        </div>
        <div className="row" style={{ gap: 16, marginTop: 12 }}>
          <div className="t12 mut">
            计划 <b className="num" style={{ color: "var(--ink)" }}>7h20m</b>
          </div>
          <div className="t12 mut">
            实际 <b className="num" style={{ color: "var(--ink)" }}>5h48m</b>
          </div>
          <div className="t12 mut">
            偏差 <b className="num" style={{ color: "var(--clay)" }}>−1h32m</b>
          </div>
        </div>
      </div>

      {/* 团团问候 */}
      <div
        className="c tint-p sm"
        style={{ margin: "0 14px 12px", display: "flex", gap: 10, alignItems: "center", padding: "11px 13px" }}
      >
        <TuanTuan name="tt-hello" size={38} />
        <div className="t12" style={{ lineHeight: 1.55 }}>
          团团：今天排了 6 段，已完成 {doneCount} 段。
          <br />
          <span style={{ color: "var(--ink2)" }}>下午「运动」还没动静，要现在开始吗？</span>
        </div>
      </div>

      {/* AI 药丸 */}
      <button type="button" className="ai-pill" style={{ width: "100%", textAlign: "left" }} onClick={() => setSheet("ai")}>
        <Icon name="ic-sparkle" className="i16" style={{ stroke: "var(--peach)" }} />
        <span className="t12 b6">跟 AI 说一句话，生成计划</span>
        <Icon name="ic-right" className="i16" style={{ stroke: "var(--ink3)" }} />
      </button>

      {/* PLAN / ACTUAL 标题 */}
      <div className="row between" style={{ margin: "6px 18px 9px" }}>
        <span className="t12 b6" style={{ color: "var(--ink2)", letterSpacing: ".05em" }}>
          计划 PLAN
        </span>
        <span className="t12 b6" style={{ color: "var(--ink2)", letterSpacing: ".05em" }}>
          实际 ACTUAL
        </span>
      </div>

      {/* 双列时间轴 */}
      <div className="dual">
        <div className="col">
          {plan.map((b) => (
            <div
              key={b.id}
              className="blk plan"
              style={{ borderLeft: `4px solid var(--${b.color})` }}
            >
              <div className="t11 b6 num">{b.time}</div>
              <div className="t12" style={{ marginTop: 2 }}>
                {b.label}
              </div>
            </div>
          ))}
        </div>
        <div className="col">
          {actual.map((b) => {
            const empty = !b.done && /未记录|待开始/.test(b.label);
            if (empty) {
              return (
                <div key={b.id} className="blk none">
                  <div className="t11 mut3 num">{b.time}</div>
                  <div className="t11 mut3" style={{ marginTop: 2 }}>
                    {b.label}
                  </div>
                </div>
              );
            }
            return (
              <button
                key={b.id}
                type="button"
                className="blk act"
                style={{
                  borderLeft: `4px solid var(--${b.color})`,
                  background: `var(--${b.color}S)`,
                  width: "100%",
                  textAlign: "left",
                }}
                onClick={() => toggleBlockDone(b.id)}
              >
                <div className="row between">
                  <div className="t11 b6 num">{b.time}</div>
                  <Icon
                    name="ic-check"
                    className="i15"
                    style={{ stroke: "var(--sage)" }}
                  />
                </div>
                <div className="t12" style={{ marginTop: 2 }}>
                  {b.label}
                </div>
                {b.custom && (
                  <span className="mk">
                    <Icon name="ic-leaf" className="i13" style={{ stroke: "var(--sage)", fill: "var(--sageS)" }} />
                  </span>
                )}
              </button>
            );
          })}
        </div>
      </div>

      <div className="row" style={{ gap: 7, margin: "11px 18px 0", alignItems: "center" }}>
        <span className="mk2">
          <Icon name="ic-leaf" className="i13" style={{ stroke: "var(--sage)", fill: "var(--sageS)" }} />
        </span>
        <span className="t11 mut3">含自定义补充的记录</span>
      </div>

      <button
        type="button"
        className="btn sm soft"
        style={{ margin: "14px 14px 4px", width: "auto", display: "flex", alignItems: "center", justifyContent: "center", gap: 6 }}
        onClick={() => router.push("/log/b7")}
      >
        查看记录详情示例 →
      </button>
    </div>
  );
}
