"use client";

import { useStore } from "@/lib/store";
import Icon from "@/components/Icon";
import TuanTuan from "@/components/TuanTuan";

const GRID: [string, string, string, string][] = [
  ["项目/标签", "ic-tag", "#FFF1EA", "#E4885F"],
  ["提醒设置", "ic-bell", "#F4EFFA", "#A78CD6"],
  ["外观主题", "ic-palette", "#FFF8E7", "#D4A843"],
  ["数据备份", "ic-cloud", "#EDF5EE", "#6FAE7B"],
  ["分类管理", "ic-board", "#F7F1EA", "#B88D72"],
  ["计划", "ic-target", "#EAF3F7", "#6BA3C7"],
  ["行为链", "ic-flag", "#F7F1EA", "#B88D72"],
];

const QUICK: [string, string, string][] = [
  ["ic-cal", "小部件", "在桌面查看今日时间块"],
  ["ic-pin", "悬浮窗", "计时悬浮球与快捷操作"],
  ["ic-bell", "通知栏", "提醒样式与免打扰"],
  ["ic-sparkle", "快捷指令", "Siri / 小爱 / 捷径接入"],
  ["ic-wave", "NFC", "贴纸一碰开始计时"],
];

const OTHER: [string, string, string][] = [
  ["ic-bulb", "意见反馈", "遇到问题告诉我们"],
  ["ic-book", "帮助手册", "功能说明与使用技巧"],
  ["ic-heart", "关于", "版本 · 隐私 · 协议"],
];

export default function MePage() {
  const user = useStore((s) => s.user);
  const setUser = useStore((s) => s.setUser);
  const ai = useStore((s) => s.ai);
  const setAIKey = useStore((s) => s.setAIKey);
  const exportData = useStore((s) => s.exportData);
  const showToast = useStore((s) => s.showToast);
  const prompt = useStore((s) => s.prompt);

  const doExport = () => {
    const json = exportData();
    const blob = new Blob([json], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "timemaker-backup.json";
    a.click();
    URL.revokeObjectURL(url);
    showToast("已导出备份 JSON");
  };

  const editName = async () => {
    const n = await prompt({ title: "昵称", defaultValue: user.name });
    if (n && n.trim()) {
      setUser({ name: n.trim() });
      showToast("已更新昵称");
    }
  };

  const editKey = async () => {
    const k = await prompt({
      title: `AI 模块 · 当前服务商 ${ai.provider}\n粘贴 API Key（仅存本机）`,
      defaultValue: ai.key,
    });
    if (k !== null) {
      setAIKey(k);
      showToast(k ? "已保存 Key · 自备 API 已启用" : "已切换为演示模式");
    }
  };

  const onGrid = (nm: string) => {
    if (nm === "数据备份") doExport();
    else showToast(`打开 ${nm}（演示）`);
  };

  return (
    <div style={{ paddingBottom: 8 }}>
      <div className="me-head">
        <div className="t20 b7">我的</div>
        <Icon name="ic-set" className="i20" style={{ stroke: "var(--ink)" }} />
      </div>

      {/* profile */}
      <button
        type="button"
        className="c"
        style={{ margin: "0 14px 12px", padding: "13px 14px", display: "flex", alignItems: "center", gap: 12, width: "100%", textAlign: "left" }}
        onClick={editName}
      >
        <TuanTuan name="tt-bust" size={46} />
        <div style={{ flex: 1 }}>
          <div className="t16 b7">{user.name}</div>
          <div className="t11 mut3" style={{ marginTop: 2 }}>
            你的时间规划搭子 · 已陪你 {user.daysWithTuan} 天
          </div>
        </div>
        <Icon name="ic-right" className="i16" style={{ stroke: "var(--ink3)" }} />
      </button>

      {/* AI 模块 */}
      <button
        type="button"
        className="c"
        style={{ margin: "0 14px 12px", padding: 0, overflow: "hidden", width: "100%", textAlign: "left" }}
        onClick={editKey}
      >
        <div className="me-ai">
          <div className="me-ai-l">
            <div
              style={{ width: 34, height: 34, borderRadius: 10, background: "var(--peachS)", display: "flex", alignItems: "center", justifyContent: "center", flex: "none" }}
            >
              <Icon name="ic-sparkle" className="i18" style={{ stroke: "var(--peach)" }} />
            </div>
            <div>
              <div className="t14 b7">AI 模块</div>
              <div className="t11 mut3" style={{ marginTop: 1 }}>
                {ai.provider} · {ai.key ? "已启用" : "演示模式"} · 仅存本机
              </div>
            </div>
          </div>
          <Icon name="ic-right" className="i15" style={{ stroke: "var(--ink3)" }} />
        </div>
      </button>

      {/* 网格 */}
      <div className="c" style={{ margin: "0 14px 12px", padding: 14 }}>
        <div className="me-grid">
          {GRID.map(([nm, ic, bg, col]) => (
            <button
              key={nm}
              type="button"
              className="me-gitem"
              onClick={() => onGrid(nm)}
              aria-label={nm}
            >
              <div className="me-gicon" style={{ background: bg }}>
                <Icon name={ic} size={22} style={{ stroke: col }} />
              </div>
              <span className="me-gtxt">{nm}</span>
            </button>
          ))}
        </div>
      </div>

      {/* 快捷计时 */}
      <div className="me-sect">
        <div className="me-sect-title">快捷计时</div>
        <div className="me-sect-body">
          {QUICK.map(([ic, nm, sub]) => (
            <button
              key={nm}
              type="button"
              className="me-row"
              onClick={() => showToast(`打开 ${nm}（演示）`)}
            >
              <Icon name={ic} className="i18" style={{ stroke: "var(--ink2)" }} />
              <div className="me-row-t">
                <div className="t13 b7">{nm}</div>
                <div className="t11 mut3">{sub}</div>
              </div>
              <Icon name="ic-right" className="i15" style={{ stroke: "var(--ink3)" }} />
            </button>
          ))}
        </div>
      </div>

      {/* 其他 */}
      <div className="me-sect">
        <div className="me-sect-title">其他</div>
        <div className="me-sect-body">
          {OTHER.map(([ic, nm, sub]) => (
            <button
              key={nm}
              type="button"
              className="me-row"
              onClick={() => showToast(`打开 ${nm}（演示）`)}
            >
              <Icon name={ic} className="i18" style={{ stroke: "var(--ink2)" }} />
              <div className="me-row-t">
                <div className="t13 b7">{nm}</div>
                <div className="t11 mut3">{sub}</div>
              </div>
              <Icon name="ic-right" className="i15" style={{ stroke: "var(--ink3)" }} />
            </button>
          ))}
        </div>
      </div>
    </div>
  );
}
