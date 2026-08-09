"use client";

import { useMemo, useState } from "react";
import { useRouter } from "next/navigation";
import { useStore } from "@/lib/store";
import type { TimeBlock, ColorKey } from "@/lib/types";
import Icon from "@/components/Icon";
import {
  ResponsiveContainer,
  AreaChart,
  Area,
  XAxis,
  YAxis,
  Tooltip,
  BarChart,
  Bar,
  PieChart,
  Pie,
  Cell,
} from "recharts";

type Range = "day" | "week" | "month" | "year" | "custom";
type TopTab = "daily" | "analysis" | "tags";

const DAYS = ["一", "二", "三", "四", "五", "六", "日"];
const DAY_MINS = 24 * 60;

const CATEGORIES: { key: ColorKey; name: string; color: string }[] = [
  { key: "peach", name: "资料分析", color: "#E4885F" },
  { key: "lilac", name: "申论", color: "#9E8FC9" },
  { key: "butter", name: "判断推理", color: "#DDB35C" },
  { key: "sage", name: "言语理解", color: "#87A991" },
  { key: "rose", name: "数量关系", color: "#DC9AA3" },
  { key: "brown", name: "常识/政治", color: "#A9805F" },
  { key: "clay", name: "其他", color: "#C8735F" },
];

const UNRECORDED = { name: "未记录", color: "#E5E2DD" };

function durOf(time: string): number {
  const m = time.match(/(\d{1,2}):(\d{2})\s*[–-]\s*(\d{1,2}):(\d{2})/);
  if (!m) return 60;
  const h1 = +m[1], mi1 = +m[2], h2 = +m[3], mi2 = +m[4];
  let mins = h2 * 60 + mi2 - (h1 * 60 + mi1);
  if (mins <= 0) mins += 24 * 60;
  return mins;
}

function fmtMin(mins: number): string {
  const h = Math.floor(mins / 60);
  const m = mins % 60;
  if (h > 0 && m > 0) return `${h}时${m}分`;
  if (h > 0) return `${h}时`;
  return `${m}分`;
}

function fmtCompact(mins: number): string {
  const h = Math.floor(mins / 60);
  const m = mins % 60;
  return h > 0 ? `${h}h${m}m` : `${m}m`;
}

function colorName(c: ColorKey): string {
  return CATEGORIES.find((x) => x.key === c)?.name ?? "其他";
}

function colorHex(c: ColorKey): string {
  return CATEGORIES.find((x) => x.key === c)?.color ?? UNRECORDED.color;
}

function blocksByColor(blocks: TimeBlock[]): Record<ColorKey, number> {
  const map: Partial<Record<ColorKey, number>> = {};
  const actual = blocks.filter((b) => b.kind === "actual");
  for (const b of actual) {
    map[b.color] = (map[b.color] || 0) + durOf(b.time);
  }
  return map as Record<ColorKey, number>;
}

interface WeekRow {
  day: string;
  total: number;
  unrecorded: number;
  [key: string]: number | string;
}

// 生成一周示例数据，最后一天（周日）并入真实 blocks
function buildWeekData(blocks: TimeBlock[]): WeekRow[] {
  const todayColorMins = blocksByColor(blocks);
  // 模拟真实备考日：每天 5.5–8 小时，分配到各科目
  const examples = [
    { peach: 90, lilac: 120, butter: 75, sage: 90, rose: 45, brown: 30, clay: 0 },   // 450m
    { peach: 120, lilac: 60, butter: 90, sage: 120, rose: 0, brown: 45, clay: 0 },   // 435m
    { peach: 75, lilac: 150, butter: 60, sage: 60, rose: 60, brown: 30, clay: 15 },  // 450m
    { peach: 60, lilac: 90, butter: 120, sage: 90, rose: 0, brown: 45, clay: 0 },   // 405m
    { peach: 0, lilac: 105, butter: 90, sage: 150, rose: 0, brown: 60, clay: 0 },    // 405m
    { peach: 150, lilac: 0, butter: 90, sage: 75, rose: 90, brown: 0, clay: 30 },   // 435m
  ];
  const rows = DAYS.map((d, i) => {
    const src = i < 6 ? examples[i] : todayColorMins;
    const rec = CATEGORIES.reduce((sum, c) => sum + (src[c.key] || 0), 0);
    const unrecorded = Math.max(0, DAY_MINS - rec);
    return {
      day: d,
      total: rec,
      unrecorded,
      ...CATEGORIES.reduce((acc, c) => ({ ...acc, [c.name]: src[c.key] || 0 }), {}),
    };
  });
  return rows;
}

function calcTotals(week: WeekRow[]) {
  const cats = CATEGORIES.map((c) => ({ name: c.name, value: week.reduce((a, r) => a + (r[c.name] as number), 0), color: c.color }));
  const recorded = cats.reduce((a, c) => a + c.value, 0);
  const totalUnrecorded = week.reduce((a, r) => a + r.unrecorded, 0);
  const totalMins = recorded + totalUnrecorded || 1;
  return {
    recorded,
    totalUnrecorded,
    totalMins,
    cats,
    donut: [
      ...cats.filter((c) => c.value > 0),
      { name: "未记录", value: totalUnrecorded, color: UNRECORDED.color },
    ],
  };
}

export default function StatsPage() {
  const router = useRouter();
  const showToast = useStore((s) => s.showToast);
  const blocks = useStore((s) => s.blocks);

  const [topTab, setTopTab] = useState<TopTab>("analysis");
  const [range, setRange] = useState<Range>("week");
  const [expanded, setExpanded] = useState({
    compare: true,
    stack: true,
    dist: true,
    total: true,
  });

  const week = useMemo(() => buildWeekData(blocks), [blocks]);
  const totals = useMemo(() => calcTotals(week), [week]);

  const onTopTab = (t: TopTab) => {
    setTopTab(t);
    if (t === "daily") router.push("/");
  };

  const dateRangeText = "08.03 - 08.09";

  return (
    <div className="stats-root">
      {/* 顶部导航 */}
      <div className="stats-topnav">
        <div className="stats-tabs">
          <button type="button" className={topTab === "daily" ? "on" : ""} onClick={() => onTopTab("daily")}>
            日常
          </button>
          <button type="button" className={topTab === "analysis" ? "on" : ""} onClick={() => onTopTab("analysis")}>
            分析
          </button>
          <button type="button" className={topTab === "tags" ? "on" : ""} onClick={() => onTopTab("tags")}>
            标签
          </button>
        </div>
        <div className="row" style={{ gap: 4 }}>
          <button type="button" className="iconbtn" aria-label="筛选" onClick={() => showToast("筛选即将上线")}>
            <Icon name="ic-filter" className="i18" />
          </button>
          <button type="button" className="iconbtn" aria-label="设置" onClick={() => router.push("/me")}>
            <Icon name="ic-set" className="i18" />
          </button>
        </div>
      </div>

      {/* 时间维度 */}
      <div className="stats-toolbar">
        <div className="stats-seg">
          {(["day", "week", "month", "year", "custom"] as Range[]).map((r) => {
            const label = r === "day" ? "日" : r === "week" ? "周" : r === "month" ? "月" : r === "year" ? "年" : "自";
            return (
              <button key={r} type="button" className={range === r ? "on" : ""} onClick={() => setRange(r)}>
                {label}
              </button>
            );
          })}
        </div>
        <div className="stats-date">
          <Icon name="ic-cal" className="i14" />
          <span>{dateRangeText}</span>
          <Icon name="ic-right" className="i14" />
        </div>
      </div>

      {/* 标签（科目）聚合视图 */}
      {topTab === "tags" && <TagsView week={week} totals={totals} cats={CATEGORIES} />}

      {/* 单日时长对比（分析视图） */}
      {topTab !== "tags" && (
        <>
        <Panel
          title="单日时长对比"
          expanded={expanded.compare}
          onToggle={() => setExpanded((p) => ({ ...p, compare: !p.compare }))}
        >
        <div className="stats-chart-h">
          <ResponsiveContainer width="100%" height={200}>
            <AreaChart data={week} margin={{ top: 8, right: 8, left: -8, bottom: 0 }}>
              <defs>
                <linearGradient id="stat-area" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="0%" stopColor="var(--peach)" stopOpacity={0.35} />
                  <stop offset="100%" stopColor="var(--peach)" stopOpacity={0.04} />
                </linearGradient>
              </defs>
              <XAxis dataKey="day" tickLine={false} axisLine={false} tick={{ fontSize: 11, fill: "var(--ink3)" }} />
              <YAxis
                tickLine={false}
                axisLine={false}
                tick={{ fontSize: 10, fill: "var(--ink3)" }}
                width={40}
                tickFormatter={(v) => `${Math.round((v as number) / 60)}h`}
              />
              <Tooltip
                formatter={(v: number) => [fmtCompact(v), "已记录"]}
                labelFormatter={(l) => `周${l}`}
                contentStyle={{ borderRadius: 10, border: "1px solid var(--line)", fontSize: 12 }}
              />
              <Area
                type="monotone"
                dataKey="total"
                stroke="var(--peach)"
                strokeWidth={2.2}
                fill="url(#stat-area)"
              />
            </AreaChart>
          </ResponsiveContainer>
        </div>
      </Panel>

      {/* 单日时长汇总 */}
      <Panel
        title="单日时长汇总"
        expanded={expanded.stack}
        onToggle={() => setExpanded((p) => ({ ...p, stack: !p.stack }))}
      >
        <div className="stats-chart-h">
          <ResponsiveContainer width="100%" height={200}>
            <BarChart data={week} margin={{ top: 8, right: 8, left: -8, bottom: 0 }}>
              <XAxis dataKey="day" tickLine={false} axisLine={false} tick={{ fontSize: 11, fill: "var(--ink3)" }} />
              <YAxis
                domain={[0, 12 * 60]}
                tickLine={false}
                axisLine={false}
                tick={{ fontSize: 10, fill: "var(--ink3)" }}
                width={40}
                tickFormatter={(v) => `${Math.round((v as number) / 60)}h`}
              />
              <Tooltip
                formatter={(v: number, name: string) => [fmtCompact(v), name]}
                labelFormatter={(l) => `周${l}`}
                contentStyle={{ borderRadius: 10, border: "1px solid var(--line)", fontSize: 12 }}
              />
              {CATEGORIES.map((c) => (
                <Bar key={c.name} dataKey={c.name} stackId="a" fill={c.color} radius={[0, 0, 0, 0]} barSize={20} />
              ))}
            </BarChart>
          </ResponsiveContainer>
        </div>
      </Panel>

      {/* 时间分布 - 与单日汇总使用相同堆叠数据，作为横向总览 */}
      <Panel
        title="时间分布"
        expanded={expanded.dist}
        onToggle={() => setExpanded((p) => ({ ...p, dist: !p.dist }))}
      >
        <div className="stats-chart-h">
          <ResponsiveContainer width="100%" height={200}>
            <BarChart data={week} margin={{ top: 8, right: 8, left: -8, bottom: 0 }} stackOffset="expand">
              <XAxis dataKey="day" tickLine={false} axisLine={false} tick={{ fontSize: 11, fill: "var(--ink3)" }} />
              <YAxis
                tickLine={false}
                axisLine={false}
                tick={{ fontSize: 10, fill: "var(--ink3)" }}
                width={40}
                tickFormatter={(v) => `${Math.round((v as number) * 100)}%`}
              />
              <Tooltip
                formatter={(v: number, name: string) => [`${((v as number) * 100).toFixed(1)}%`, name]}
                labelFormatter={(l) => `周${l}`}
                contentStyle={{ borderRadius: 10, border: "1px solid var(--line)", fontSize: 12 }}
              />
              {CATEGORIES.map((c) => (
                <Bar
                  key={c.name}
                  dataKey={c.name}
                  stackId="b"
                  fill={c.color}
                  barSize={20}
                />
              ))}
            </BarChart>
          </ResponsiveContainer>
        </div>
      </Panel>

      {/* 总时长汇总 */}
      <Panel
        title="总时长汇总"
        expanded={expanded.total}
        onToggle={() => setExpanded((p) => ({ ...p, total: !p.total }))}
      >
        <div className="stats-donut-wrap">
          <div className="stats-donut">
            <ResponsiveContainer width="100%" height={160}>
              <PieChart>
                <Pie
                  data={totals.donut}
                  dataKey="value"
                  nameKey="name"
                  innerRadius={58}
                  outerRadius={72}
                  paddingAngle={totals.donut.length > 1 ? 2 : 0}
                  stroke="none"
                >
                  {totals.donut.map((d) => (
                    <Cell key={d.name} fill={d.color} />
                  ))}
                </Pie>
              </PieChart>
            </ResponsiveContainer>
            <div className="stats-donut-label">
              <div className="t11 mut3">总时长</div>
              <div className="t15 b7 num">{fmtCompact(totals.recorded)}</div>
            </div>
          </div>
        </div>

        <div className="stats-legend">
          {totals.donut.map((d) => {
            const pct = totals.totalMins ? Math.round((d.value / totals.totalMins) * 1000) / 10 : 0;
            const count = d.name === "未记录" ? 0 : week.reduce((a, r) => a + ((r[d.name] as number) > 0 ? 1 : 0), 0);
            return (
              <div key={d.name} className="stats-legend-row">
                <div className="stats-dot" style={{ background: d.color }}>
                  {d.name.slice(0, 1)}
                </div>
                <div className="stats-legend-info">
                  <div className="stats-legend-name">
                    <span>{d.name}</span>
                    {d.name !== "未记录" && (
                      <span className="stats-legend-cnt">({count}次)</span>
                    )}
                  </div>
                  <div className="stats-legend-bar">
                    <i style={{ width: `${pct}%`, background: d.color }} />
                  </div>
                </div>
                <div className="stats-legend-val">
                  <div>{fmtMin(d.value)}</div>
                  <div className="t10 mut3">{pct.toFixed(1)}%</div>
                </div>
                <Icon name="ic-right" className="i14" />
              </div>
            );
          })}
        </div>
      </Panel>
        </>
      )}

      <div style={{ height: 20 }} />
    </div>
  );
}

function Panel({
  title,
  expanded,
  onToggle,
  children,
}: {
  title: string;
  expanded: boolean;
  onToggle: () => void;
  children: React.ReactNode;
}) {
  return (
    <div className="stats-card">
      <button type="button" className="stats-card-h" onClick={onToggle} aria-expanded={expanded}>
        <span>{title}</span>
        <Icon name={expanded ? "ic-chevron-up" : "ic-chevron-down"} className="i16" />
      </button>
      {expanded && <div className="stats-card-b">{children}</div>}
    </div>
  );
}

function TagsView({
  week,
  totals,
  cats,
}: {
  week: WeekRow[];
  totals: ReturnType<typeof calcTotals>;
  cats: typeof CATEGORIES;
}) {
  const data = totals.cats.filter((c) => c.value > 0);
  const totalMins = data.reduce((a, c) => a + c.value, 0) || 1;
  return (
    <div>
      <div className="sec">
        <h3>标签 / 科目时长分布</h3>
        <span className="t11 mut3">本周各科目累计投入（点「分析」看每日明细）</span>
      </div>
      <div className="c" style={{ margin: "0 14px 12px", padding: 14 }}>
        <div className="stats-donut-wrap">
          <div className="stats-donut">
            <ResponsiveContainer width="100%" height={160}>
              <PieChart>
                <Pie
                  data={data}
                  dataKey="value"
                  nameKey="name"
                  innerRadius={58}
                  outerRadius={72}
                  paddingAngle={data.length > 1 ? 2 : 0}
                  stroke="none"
                >
                  {data.map((d) => (
                    <Cell key={d.name} fill={d.color} />
                  ))}
                </Pie>
              </PieChart>
            </ResponsiveContainer>
            <div className="stats-donut-label">
              <div className="t11 mut3">总时长</div>
              <div className="t15 b7 num">{fmtCompact(totalMins)}</div>
            </div>
          </div>
        </div>
        <div className="stats-legend">
          {data.map((d) => {
            const pct = Math.round((d.value / totalMins) * 1000) / 10;
            const count = week.reduce((a, r) => a + ((r[d.name] as number) > 0 ? 1 : 0), 0);
            return (
              <div key={d.name} className="stats-legend-row">
                <div className="stats-dot" style={{ background: d.color }}>
                  {d.name.slice(0, 1)}
                </div>
                <div className="stats-legend-info">
                  <div className="stats-legend-name">
                    <span>{d.name}</span>
                    <span className="stats-legend-cnt">({count}次)</span>
                  </div>
                  <div className="stats-legend-bar">
                    <i style={{ width: `${pct}%`, background: d.color }} />
                  </div>
                </div>
                <div className="stats-legend-val">
                  <div>{fmtMin(d.value)}</div>
                  <div className="t10 mut3">{pct.toFixed(1)}%</div>
                </div>
                <Icon name="ic-right" className="i14" />
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
}
