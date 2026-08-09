"use client";

import { useEffect, useState } from "react";
import { useStore } from "@/lib/store";
import { daysUntil } from "@/lib/calc";
import { callAI, AIError } from "@/lib/ai";
import type { ColorKey } from "@/lib/types";
import Icon from "@/components/Icon";
import TuanTuan from "@/components/TuanTuan";

const COLORS: ColorKey[] = ["peach", "lilac", "butter", "sage", "rose", "brown", "clay"];
const IMP_LABEL: Record<string, string> = { must: "必须", imp: "重要", norm: "常规" };

const REPLAN_SYSTEM =
  "你是「团团」，公务员备考规划助手。根据用户给出的参考方案、考试节点与每日配额，输出具体、可执行的未来 7 天每日计划（含时间段、科目、时长），并简述调整理由。用中文，可带 emoji。";

export default function PlanPage() {
  const reference = useStore((s) => s.reference);
  const resources = useStore((s) => s.resources);
  const bigNodes = useStore((s) => s.bigNodes);
  const smallNodes = useStore((s) => s.smallNodes);
  const monthPlan = useStore((s) => s.monthPlan);
  const weekPlan = useStore((s) => s.weekPlan);
  const dayPlan = useStore((s) => s.dayPlan);
  const planTab = useStore((s) => s.planTab);
  const setPlanTab = useStore((s) => s.setPlanTab);
  const setSheet = useStore((s) => s.setSheet);
  const updateReference = useStore((s) => s.updateReference);
  const updateResource = useStore((s) => s.updateResource);
  const toggleResourceRemind = useStore((s) => s.toggleResourceRemind);
  const toggleDayPlanDone = useStore((s) => s.toggleDayPlanDone);
  const showToast = useStore((s) => s.showToast);
  const prompt = useStore((s) => s.prompt);
  const ai = useStore((s) => s.ai);
  const showAIResult = useStore((s) => s.showAIResult);
  const addResource = useStore((s) => s.addResource);

  const [cd, setCd] = useState(113);
  useEffect(() => setCd(daysUntil("2026-11-29")), []);

  const [replanning, setReplanning] = useState(false);

  const replan = async () => {
    if (!(ai.key && ai.provider)) {
      showToast("先到「我的 → AI 模块」配置自备 Key，团团才能真重排");
      return;
    }
    setReplanning(true);
    try {
      const refText = reference
        .map((r) => `${r.name}：${r.course}（每日配额 ${r.dailyQuota}）`)
        .join("\n");
      const userMsg =
        "我正在备考公务员（国考 11/29、广东省考 12 月上旬、陕西省考 3 月中旬）。当前参考方案：\n" +
        refText +
        "\n\n请根据近期节点和每日配额，给我一份接下来 7 天的可执行每日计划（含时间段、科目、时长），并说明调整理由。";
      const reply = await callAI({
        provider: ai.provider,
        key: ai.key,
        system: REPLAN_SYSTEM,
        messages: [{ role: "user", content: userMsg }],
        maxTokens: 1500,
      });
      showAIResult(reply || "（团团没有返回内容）");
    } catch (e) {
      showAIResult("⚠️ " + (e instanceof AIError ? e.message : "调用失败，请稍后重试"));
    } finally {
      setReplanning(false);
    }
  };

  const addMyRes = async () => {
    const name = await prompt({ title: "资料名称", placeholder: "如：某机构真题卷" });
    if (!name || !name.trim()) return;
    const sub = (await prompt({ title: "说明", placeholder: "如：科目 / 用途" })) ?? "";
    addResource({
      name: name.trim(),
      time: "自选时间",
      sub: sub.trim() || "我的资料",
      color: COLORS[resources.length % COLORS.length],
      official: false,
      remind: false,
    });
    showToast("已添加资料");
  };

  return (
    <div style={{ paddingBottom: 8 }}>
      {/* 宏观卡 */}
      <div className="c macro" style={{ margin: "0 14px 10px", padding: 14 }}>
        <div className="row between">
          <div className="row" style={{ gap: 9 }}>
            <TuanTuan name="tt-bust" size={36} />
            <div>
              <div className="t15 b7">考公 · 一句话启动</div>
              <div className="t11 mut3" style={{ marginTop: 2 }}>
                你说「我要考公」，团团已查资料并排出全部计划
              </div>
            </div>
          </div>
          <span className="chip" style={{ background: "var(--lilacS)", color: "#6E5FA8", borderColor: "#E0D6F2" }}>
            进行中
          </span>
        </div>
        <div className="row" style={{ gap: 16, marginTop: 13 }}>
          <div>
            <div className="t11 mut3">最近目标</div>
            <div className="t14 b7" style={{ marginTop: 2 }}>国考 11/29</div>
          </div>
          <div>
            <div className="t11 mut3">国考倒计时</div>
            <div className="t14 b7 num" style={{ marginTop: 2, color: "var(--clay)" }}>{cd} 天</div>
          </div>
          <div>
            <div className="t11 mut3">广东/陕西考</div>
            <div className="t14 b7 num" style={{ marginTop: 2 }}>12月/3月</div>
          </div>
        </div>
        <button
          type="button"
          className="btn sm soft"
          style={{ marginTop: 12, width: "100%" }}
          onClick={replan}
          disabled={replanning}
        >
          {replanning ? "团团规划中…" : "让团团重新规划 / 调整方案"}
        </button>
      </div>

      {/* 上传区 */}
      <button type="button" className="upzone" style={{ margin: "0 14px 10px", width: "100%", textAlign: "left" }} onClick={() => setSheet("ai")}>
        <Icon name="ic-book" className="i18" style={{ stroke: "var(--peach)" }} />
        <div style={{ flex: 1 }}>
          <div className="t13">上传你的计划文件 / 图片</div>
          <div className="t11">
            团团读取后自动识别各科老师、课时长、时间节点 → 更新下方参考方案
          </div>
        </div>
        <Icon name="ic-right" className="i16" style={{ stroke: "var(--ink3)" }} />
      </button>

      {/* 子 tab */}
      <div className="row subtabs" style={{ margin: "0 14px 10px" }}>
        {([
          ["ref", "参考方案"],
          ["res", "资料"],
          ["node", "节点"],
          ["plan", "计划"],
        ] as const).map(([k, label]) => (
          <button
            key={k}
            type="button"
            className={`vt ${planTab === k ? "on" : ""}`}
            onClick={() => setPlanTab(k)}
          >
            {label}
          </button>
        ))}
      </div>

      {/* 面板：参考方案 */}
      {planTab === "ref" && (
        <div>
          <div className="sec">
            <h3>参考方案 · 先定方案，再生成每日计划</h3>
            <span className="t11 mut3">团团按「我要考公」聚合课程，可随时改</span>
          </div>
          <div className="ref-wrap">
            {reference.map((r) => (
              <div key={r.id} className="ref" style={{ borderLeft: `4px solid var(--${r.color})` }}>
                <div className="row between" style={{ alignItems: "center" }}>
                  <div className="t14 b7">{r.name}</div>
                  <button
                    type="button"
                    className="ref-edit"
                    onClick={async () => {
                      const v = await prompt({ title: `修改「${r.name}」的课程 / 老师`, defaultValue: r.course });
                      if (v !== null) {
                        updateReference(r.id, { course: v });
                        showToast("已更新参考方案");
                      }
                    }}
                  >
                    <Icon name="ic-edit" className="i13" style={{ stroke: "#fff" }} />
                    编辑
                  </button>
                </div>
                <div className="ref-grid">
                  <div>
                    <span className="k">课程</span>
                    <span className="v">{r.course}</span>
                  </div>
                  <div>
                    <span className="k">单节时长</span>
                    <span className="v">{r.durationPerLesson}</span>
                  </div>
                  <div>
                    <span className="k">总节数</span>
                    <span className="v">{r.total}</span>
                  </div>
                  <div>
                    <span className="k">每日配额</span>
                    <span className="v b6" style={{ color: "var(--clay)" }}>{r.dailyQuota}</span>
                  </div>
                </div>
                <div className="ref-bank">
                  <span className="k">题库 / 资料</span> {r.bank}
                </div>
                <div className="ref-foot">依据此方案，团团自动生成每日计划 →</div>
              </div>
            ))}
          </div>
          <div
            className="c tint-p sm"
            style={{ margin: "0 14px 12px", display: "flex", gap: 9, alignItems: "center", padding: "10px 12px" }}
          >
            <span className="mk2">
              <Icon name="ic-leaf" className="i14" style={{ stroke: "var(--sage)", fill: "var(--sageS)" }} />
            </span>
            <div className="t11" style={{ lineHeight: 1.5 }}>
              换老师或调整课时长，<b>每日计划会随之重算</b>。例如资料分析换老师 → 单节时长与结束时间改变 → 团团重排后续节点。
            </div>
          </div>
        </div>
      )}

      {/* 面板：资料 */}
      {planTab === "res" && (
        <div>
          <div className="sec">
            <h3>团团查到的资料</h3>
            <span className="t11 mut3">联网核实 · 点「编辑」可纠错 · 也能加你自己的</span>
          </div>
          <div className="res-wrap">
            {resources.map((r) => (
              <div key={r.id} className="res" style={{ borderLeft: `4px solid var(--${r.color})` }}>
                <div className="row between" style={{ alignItems: "center" }}>
                  <div className="t13 b7">{r.name}</div>
                  <button
                    type="button"
                    className="res-edit"
                    onClick={async () => {
                      const v = await prompt({ title: `修改「${r.name}」的时间`, defaultValue: r.time });
                      if (v !== null) {
                        updateResource(r.id, { time: v });
                        showToast("已更新资料");
                      }
                    }}
                  >
                    <Icon name="ic-edit" className="i13" />
                    编辑
                  </button>
                </div>
                <div className="t12" style={{ marginTop: 5, lineHeight: 1.5 }}>
                  <b style={{ color: "var(--ink)" }}>时间</b> {r.time}
                </div>
                <div className="t12" style={{ marginTop: 3, lineHeight: 1.5, color: "var(--ink2)" }}>
                  {r.sub}
                </div>
                <div className="row" style={{ marginTop: 9, gap: 6 }}>
                  {r.official && <span className="chip" style={{ background: `var(--${r.color}S)` }}>官方来源</span>}
                  <button
                    type="button"
                    className="chip"
                    style={{ background: r.remind ? "var(--sageS)" : undefined, color: r.remind ? "#5C7D67" : undefined }}
                    onClick={() => toggleResourceRemind(r.id)}
                  >
                    {r.remind ? "⏰ 已设提醒" : "加入提醒"}
                  </button>
                </div>
              </div>
            ))}
          </div>
          <button
            type="button"
            className="btn sm ghost"
            style={{ margin: "0 14px 12px", width: "100%", display: "flex", alignItems: "center", justifyContent: "center", gap: 6 }}
            onClick={addMyRes}
          >
            <Icon name="ic-plus" className="i15" style={{ stroke: "var(--peach)" }} />
            <span>添加我的资料</span>
          </button>
        </div>
      )}

      {/* 面板：节点 */}
      {planTab === "node" && (
        <div>
          <div className="sec">
            <h3>时间节点 · 卡死</h3>
            <span className="t11 mut3">小节点是计划核心，已预留缓冲，不可随意顺延</span>
          </div>
          <div className="node-grp">
            {bigNodes.map((n) => (
              <div key={n.id} className="node big">
                <span className={`dot-imp ${n.importance}`} />
                <div style={{ flex: 1 }}>
                  <div className="row between">
                    <div className="t13 b7">{n.name}</div>
                    <span className="t12 b6 num">{n.date}</span>
                  </div>
                  <div className="t11 mut3" style={{ marginTop: 2 }}>{n.note}</div>
                </div>
                <span className="rem-on">⏰已设</span>
              </div>
            ))}
          </div>
          <div className="t11 mut3" style={{ margin: "6px 16px 4px", color: "var(--clay)" }}>
            — 小节点（自定义 · 最重要 · 卡死）—
          </div>
          <div className="node-grp">
            {smallNodes.map((n) => (
              <div key={n.id} className="node small">
                <span className={`dot-imp ${n.importance}`} />
                <div style={{ flex: 1 }}>
                  <div className="row between">
                    <div className="t13 b7">{n.name}</div>
                    <span className="lock">🔒 卡死</span>
                  </div>
                  <div className="t11 mut3" style={{ marginTop: 2 }}>{n.deadline}</div>
                  <div className="t11" style={{ marginTop: 2, color: "var(--clay)" }}>⚠ {n.risk}</div>
                </div>
                <span className="t12 b6 num" style={{ color: "var(--ink)" }}>{n.deadline}</span>
              </div>
            ))}
          </div>
          <div
            className="c tint-s sm"
            style={{ margin: "0 14px 12px", display: "flex", gap: 9, alignItems: "center", padding: "10px 12px" }}
          >
            <span className="mk2">
              <Icon name="ic-leaf" className="i14" style={{ stroke: "var(--sage)", fill: "var(--sageS)" }} />
            </span>
            <div className="t11" style={{ lineHeight: 1.5 }}>
              已预留 <b>8/15 · 8/22 · 8/29</b> 为休息/缓冲日。节点仅在极端情况下调整，调整后团团会重排后续并提醒。
            </div>
          </div>
        </div>
      )}

      {/* 面板：计划钻取 */}
      {planTab === "plan" && (
        <div>
          <div className="sec">
            <h3>计划钻取 · 年 / 月 / 周 / 日</h3>
            <span className="t11 mut3">由参考方案 + 小节点自动生成</span>
          </div>
          <div className="drill">
            <div className="drill-h">
              <span className="t12 b6">📅 2026 年计划</span>
              <span className="t11 mut3">4 场考试 · 全年上岸路径</span>
            </div>
            <div className="drill-b">国考 11/29 → 广东省考 12月上旬 → 陕西省考 3月中旬 → 次年调剂</div>
          </div>
          <div className="drill">
            <div className="drill-h">
              <span className="t12 b6">🗓 月计划</span>
              <span className="t11 mut3">8–12 月</span>
            </div>
            <div className="row" style={{ gap: 7, flexWrap: "wrap", marginTop: 3 }}>
              {monthPlan.map((m) => (
                <span key={m.id} className={`mchip ${m.importance}`}>
                  {m.name}
                  <small>{m.goal}</small>
                </span>
              ))}
            </div>
          </div>
          <div className="drill">
            <div className="drill-h">
              <span className="t12 b6">📆 周计划</span>
              <span className="t11 mut3">本周（8/8 那周）</span>
            </div>
            <div className="c sm" style={{ padding: "4px 13px", marginTop: 2 }}>
              {weekPlan.map((w) => (
                <div className="li" key={w.id} style={{ padding: "9px 2px", borderBottom: "1px solid var(--line)" }}>
                  <span className={`dot-imp ${w.importance}`} />
                  <div style={{ flex: 1 }}>
                    <div className="t12 b6">{w.name}</div>
                    <div className="t11 mut3" style={{ marginTop: 2 }}>{w.deadline}</div>
                  </div>
                  <span className={`tag-imp ${w.importance}`}>{IMP_LABEL[w.importance]}</span>
                </div>
              ))}
            </div>
          </div>
          <div className="drill">
            <div className="drill-h">
              <span className="t12 b6">📍 日计划</span>
              <span className="t11 mut3">今日 8/8 · 点方框打勾</span>
            </div>
            <div className="c sm" style={{ padding: "4px 13px", marginTop: 2 }}>
              {dayPlan.map((d) => (
                <div className="li day-item" key={d.id} style={{ padding: "9px 2px", borderBottom: "1px solid var(--line)" }}>
                  <button
                    type="button"
                    className={`clbox ${d.done ? "on" : ""}`}
                    aria-label={d.done ? "取消完成" : "标记为完成"}
                    onClick={() => toggleDayPlanDone(d.id)}
                  />
                  <div style={{ flex: 1 }}>
                    <div className="t12 b6">{d.name}</div>
                    <div className="t11 mut3" style={{ marginTop: 2 }}>{d.time}</div>
                  </div>
                  <span className={`tag-imp ${d.importance}`}>{IMP_LABEL[d.importance]}</span>
                </div>
              ))}
            </div>
          </div>
          <div className="t11 mut3" style={{ margin: "0 18px 18px", lineHeight: 1.6 }}>
            你只说一句「我要考公」，团团负责查资料、定参考方案、排大小节点、倒推每日计划、到点提醒。
          </div>
        </div>
      )}
    </div>
  );
}
