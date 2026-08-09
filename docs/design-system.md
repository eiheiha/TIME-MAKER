# 设计系统（Design System）

来源：`assets/design-system.css` + 原型 `COMP_CSS`，已合并进 `app/globals.css`。

## 色板（CSS 变量）
| 变量 | 值 | 用途 |
|---|---|---|
| --cream | #FDF7F1 | 页面背景 |
| --card | #FFFFFF | 卡片背景 |
| --ink / --ink2 / --ink3 | #4A3B32 / #8A7767 / #B7A797 | 主/次/弱文字 |
| --line / --line2 | #F1E6DB / #E7D8C9 | 边框/细分隔 |
| --peach | #E4885F | 珊瑚橙主按钮/强调 |
| --lilac | #9E8FC9 | 辅助色（淡紫） |
| --sage | #87A991 | 辅助色（鼠尾草绿） |
| --butter | #DDB35C | 辅助色（奶油黄） |
| --rose | #DC9AA3 | 辅助色（柔粉） |
| --clay | #C8735F | 警告/风险 |

## 字体层级
PingFang SC / Hiragino Sans GB / Microsoft YaHei。字号类：`t10–t24`；字重 `b6`(600) / `b7`(700)；等宽数字 `num`。

## 间距 / 圆角 / 阴影
- 页面左右边距：14px（手机壳内）。
- 卡片圆角：20px（`.c`）/ 16px（`.sm`）/ 浮窗 24px 顶部。
- 按钮圆角：16px（`.btn`）/ 13px（`.sm`）。
- 输入框圆角：11px。
- 阴影：轻投影 `0 2px 9px rgba(155,115,85,.05)`；主按钮 `0 7px 16px rgba(228,136,95,.3)`。

## 图标规格
- 尺寸类：`i10 / i12 / i13 / i14 / i15 / i16 / i18 / i20 / i24`（设计图含 i10/i12/i13/i15 等小尺寸，必须显式定义，否则 SVG 回退为 300×150 巨大图标）。
- 线宽：1.7–2.1；圆角端点 `stroke-linecap/linejoin: round`。
- 全部图标与团团角色来自原始 SVG 精灵（`components/Sprite.tsx`），非图片替换。

## 页面宽度 / 安全区
- 手机壳 `.phone`：width 100%，max-width 430px；≥480px 时 height 上限 900px、圆角 42px、外发光阴影，居中显示。
- 状态栏高度 42px；底部导航 66px；屏幕 `flex:1` 纵向滚动。
- 内容底部预留 8px，避免被导航遮挡。

## 通用组件（已落地）
AppShell(手机壳) / StatusBar / BottomNav / BottomSheet(开始记录·AI) / Toast / Button / Card / Chip / Segmented / 标签网格 / 参考方案卡 / 资料卡 / 节点卡 / 备忘录卡 / 网格入口 / 分组列表 / 团团角色。后续可接 Supabase 的数据访问层位于 `lib/store.ts` 与 `lib/seed.ts`。
