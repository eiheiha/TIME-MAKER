# 时间创作家（安卓原生版）TIME MAKER · Android

对标「时间日志」的**私人时间记录 App**，用我们自己的「时间创作家」品牌重做，重点用团团 AI 把记录变省事。
纯原生 Kotlin + Jetpack Compose 实现，离线可用，数据存本地 Room 数据库。

> 用途：私人自用，不公开、不复制对方商标/图标。功能架构对标，视觉用自有品牌。

## 环境要求
- **Android Studio** Hedgehog / Iguana / Jellyfish 任一新版（自带 JDK 17 + Gradle）
- 编译用 **JDK 17**（Android Studio 默认携带，无需另装）
- `minSdk = 24`，`targetSdk / compileSdk = 34`
- 需要联网以下载依赖（首次 sync）

## 用 Android Studio 打开并运行
1. 打开 Android Studio → **Open** → 选择本文件夹（含 `settings.gradle.kts` 的目录）。
2. 等待 **Sync Project with Gradle Files** 完成（首次会下载 Gradle 8.9 + 依赖，需联网）。
   - 若提示缺少 `gradle-wrapper.jar`：在 Terminal 运行 `gradle wrapper`（需本机装了 Gradle），或直接让 Android Studio 自动补全即可。
3. 连接安卓手机（开启 **开发者选项 → USB 调试**）或新建 **Pixel 模拟器**（API 34）。
4. 点击 ▶ **Run**（或 Shift+F10）。首次启动会自动写入默认分类（学习/睡眠/生活/运动/工作/娱乐/其他）。

## 已实现（MVP）
- 📅 **日·时间轴**：竖向时间轴展示当天事件，按分类着色；前一天/后一天切换；当天总时长。
- 🐼 **一句话记一笔**：顶部输入框输入「刚背了30分钟单词」→ 团团本地解析出分类/时长/标签并自动入轴（离线可用）。
- ➕ **手动记一笔**：右下角 + 打开编辑弹窗（内容/分类/起止时间/标签/备注），点击已有事件可改可删。
- 📊 **统计**：今日各分类时长环形图 + 图例；近 7 天每日总时长条形图。
- 🏷️ **分类**：两级分类管理（MVP 已支持一级列表 + 子分类字段），自定义名称与颜色。
- 🧩 **行为链**（对标「时间日志」行为链）：从「我 → 行为链」进入。把固定顺序的事件存成链（如番茄工作法、工作日节奏），一键「启动计时」后按步骤自动推进——完成当前步自动跳下一步并开始计时，每步结束自动记一笔时间到对应分类；可新建/删除链、加载示例链。
- 👤 **我**：关于、本地备份导出/导入（JSON，存应用私有目录，可拷到电脑留存）。

> ⚠️ **升级说明（开发者）**：本版把 Room `version` 从 1 升到 2（新增 `behavior_chains` / `chain_steps` 两表）。已开启 `fallbackToDestructiveMigration()`，升级安装会**清空旧数据**重建——预览期可接受；正式发布前请改为 `AutoMigration`。

## 目录结构
```
app/src/main/java/com/timemaker/android/
├── TimeMakerApp.kt            # Application：首次启动播种默认分类
├── MainActivity.kt           # 入口 + 底部导航（日/统计/分类/我）
├── data/                     # Room：Event/Category 实体、DAO、DB、Repository
├── ui/theme/                 # 团团配色（杏桃橙/奶油/淡紫/鼠尾草绿/奶油黄）
├── ui/day/                   # 时间轴 + ViewModel
├── ui/event/                 # 事件编辑弹窗 + 时间选择器
├── ui/stats/                 # 统计页 + ViewModel
├── ui/category/              # 分类页 + ViewModel
├── ui/me/                    # 我（含备份导入导出 + 行为链入口）
├── ui/chain/                 # 行为链：列表/启动计时浮层/新建弹窗 + ViewModel
├── ui/components/            # 纯 Canvas 环形图
├── ai/QuickParse.kt          # 一句话解析（本地版，预留 LLM 接入点）
└── util/TimeUtils.kt         # 时间格式化
```

## 后续可扩展（原生专属能力，Web/PWA 做不到）
- **悬浮窗计时球**：`SYSTEM_ALERT_WINDOW` + 悬浮 `ComposeView`，边用边点一下记一笔。
- **通知栏常驻计时**：前台 `Service` + `MediaStyle` 通知，显示当前计时（行为链运行时也能挂通知）。
- **NFC 打卡**：`NFC` 标签靠近自动开始/结束某分类计时。
- **行为链增强**：步骤间预估时间到点的本地提醒/震动、链内循环（番茄长休息后回到专注）。
- **AI 联网**：在「我 → AI 设置」填自备 Key（DeepSeek/通义千问），把 `QuickParse` 换成真实 LLM 调用；并让团团基于行为链历史自动给出节奏建议。

## 与 Web 版的关系
Web/PWA 版（Next.js）在另一仓库/目录，二者共用同一套品牌与功能定义；原生版补齐手机端原生能力。
