# 交互映射（Interaction Map）

所有可点击元素 → 行为 → 影响数据 → 跳转 → 确认/Toast/撤销。

## 底部导航
- 日 / 计划 / 备忘 / 我：切换路由（`next/link`），当前项高亮。
- 中心 `＋`：打开「开始记录」BottomSheet。

## 首页 `/`
- 团团问候卡：纯展示。
- AI 药丸：打开 AI BottomSheet。
- 实际时间轴卡片：点击切换 `done`（更新 blocks）→ 完成度重算 → Toast。
- 「查看记录详情示例 →」：跳转 `/log/b7`。

## 开始记录浮窗
- 项目父标签（铅笔）：prompt 重命名项目 → `renameProject`。
- 子项目标签：单选 → `selectSub`（高亮）。
- 标签（铅笔）：prompt 新增标签 → `addTag`。
- 标签项：点击多选 → `toggleTag`。
- 取消：关闭浮窗。开始：写记录 → `startRecording` + Toast + 关闭。

## AI 浮窗
- 「加为」计划/实际：本地切换。
- 日期 chips：本地切换。
- 上传区：模拟选文件 → `uploadAIFile`（显示识别附件）。
- 条目圆点：勾选/取消 → `toggleAIEntry`。
- 发送：追加对话 → `addAIChat`。
- 添加 N 条：→ `addAIPlan` + 关闭 + Toast。

## 计划主板 `/plan`
- 上传区：打开 AI 浮窗（识别文件）。
- 子 tab：参考方案/资料/节点/计划 → `setPlanTab`。
- 参考方案「编辑」：prompt 改课程/老师 → `updateReference`。
- 资料「编辑」：prompt 改时间 → 更新 resources；「加入提醒」：→ `toggleResourceRemind`。
- 节点：展示卡死节点（展示）。
- 日计划方框：打勾/取消 → `toggleDayPlanDone`。

## 备忘录 `/memo`
- 写一条：prompt 新建 → `addMemo` + Toast。
- 筛选 chips：→ `setMemoFilter`（实时过滤）。
- 卡片编辑：prompt 改标题 → `updateMemo`。
- 卡片删除：confirm → `deleteMemo` + Toast。
- 卡片置顶：→ `toggleMemoPin`。

## 我的 `/me`
- 昵称卡：prompt 改名 → `setUser`。
- AI 模块：prompt 填 Key → `setAIKey`（持久化）。
- 网格「数据备份」：导出 JSON 下载。其他网格项：Toast 占位（演示）。
- 分组列表项：Toast 占位（演示）。

## 记录详情 `/log/[id]`
- 返回：回首页。
- 写长复盘：Toast（演示）。
- 完成：标记 done + Toast + 回首页。

## 全局
- Toast：所有写操作均有反馈。
- 数据持久化：所有写操作经 Zustand `persist` 写入 localStorage（key `timemaker-v1`），刷新不丢。
- 专注计时：store 内含 `focus` 会话，可在任意页启动/暂停/恢复/结束，刷新后按 `startedAt` 恢复剩余时间。
