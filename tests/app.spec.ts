import { test, expect, type Page } from "@playwright/test";

// 应用已用自定义弹层（role=dialog）替换了原生 window.prompt / confirm，
// 不再触发浏览器 dialog 事件。这里改为驱动自定义弹层：先等标题正确、再填 input、点「确定」。
// 注意：连续多个 prompt 复用同一个 key="dlg" 节点，弹层不会真正 detached，
// 因此用「等待下一个弹层的标题文本」来同步，而不是等待 detached。
async function answerDialog(page: Page, expectTitle: string, text: string) {
  const titleEl = page.locator('[role="dialog"] .t16.b7');
  await expect(titleEl).toHaveText(expectTitle, { timeout: 6000 });
  const input = page.locator('[role="dialog"] input.input');
  await input.fill(text);
  await page.locator('[role="dialog"]').getByRole("button", { name: "确定" }).click();
}

test.beforeEach(async ({ page }) => {
  await page.goto("/");
  await expect(page.getByText("团团：今天排了")).toBeVisible({ timeout: 15000 });
});

test("首页：日期、团团问候、AI 药丸均可见", async ({ page }) => {
  await expect(page.getByText("跟 AI 说一句话，生成计划")).toBeVisible();
  await expect(page.getByText("查看记录详情示例")).toBeVisible();
});

test("底部导航：可切换到 计划 / 备忘 / 我", async ({ page }) => {
  await page.getByRole("link", { name: "计划" }).click();
  await expect(page.getByText("考公 · 一句话启动")).toBeVisible();

  await page.getByRole("link", { name: "备忘" }).click();
  await expect(page.getByText("备忘录")).toBeVisible();

  await page.getByRole("link", { name: "我" }).click();
  await expect(page.getByText("我的")).toBeVisible();
});

test("快速记录：打开面板、选择子项、开始计时出现 Toast", async ({ page }) => {
  await page.getByRole("button", { name: "开始记录" }).click();
  await expect(page.getByText("开始记录", { exact: true })).toBeVisible();

  // 选择一个子项目（考公场景下的科目）
  await page.locator(".pg-sub", { hasText: "资料分析" }).first().click();

  await page.locator(".sheet .btn", { hasText: "开始" }).click();
  await expect(page.getByText("已开始计时")).toBeVisible({ timeout: 5000 });
});

test("AI 面板：点击药丸打开一句话生成面板", async ({ page }) => {
  await page.getByText("跟 AI 说一句话，生成计划").click();
  await expect(page.getByText("跟 AI 说一句话", { exact: true })).toBeVisible();
});

test("备忘录：新建一条后出现在列表（自定义弹层驱动）", async ({ page }) => {
  await page.getByRole("link", { name: "备忘" }).click();
  await page.getByText("写一条", { exact: true }).click();
  // 三次自定义弹层：分类=计划 / 标题=测试标题 / 内容=测试内容
  await answerDialog(page, "分类（复盘/风险/计划/提醒/亮点）", "计划");
  await answerDialog(page, "标题", "测试标题");
  await answerDialog(page, "内容（一行）", "测试内容");
  await expect(page.locator(".memo-title", { hasText: "测试标题" })).toBeVisible({ timeout: 8000 });
});

test("底部导航「统计」打开 /stats 统计页（含图表）", async ({ page }) => {
  await page.getByRole("link", { name: "统计" }).click();
  await expect(page).toHaveURL(/\/stats$/);
  await expect(page.locator(".stats-tabs button.on", { hasText: "分析" })).toBeVisible();
  await expect(page.getByText("单日时长对比")).toBeVisible();
  await expect(page.locator("svg.recharts-surface").first()).toBeVisible({ timeout: 8000 });
});

test("计划：钻取到日计划并勾选一项", async ({ page }) => {
  await page.getByRole("link", { name: "计划" }).click();
  await page.locator(".subtabs .vt", { hasText: "计划" }).click();
  const box = page.locator(".day-item .clbox").first();
  await expect(box).toBeVisible();
  await box.click();
  await expect(box).toHaveClass(/on/);
});

test("记录详情：完成按钮返回首页", async ({ page }) => {
  await page.goto("/log/b7");
  await expect(page.getByText("记录详情")).toBeVisible();
  await page.getByText("完成", { exact: true }).click();
  await expect(page).toHaveURL("/");
});

test("我：数据备份触发 JSON 下载", async ({ page }) => {
  await page.getByRole("link", { name: "我" }).click();
  await page.getByText("数据备份").click();
  await expect(page.getByText("数据备份与恢复")).toBeVisible();
  const downloadPromise = page.waitForEvent("download", { timeout: 8000 });
  await page.getByRole("button", { name: "导出" }).click();
  const download = await downloadPromise;
  expect(download.suggestedFilename()).toContain(".json");
});
