import { test } from "@playwright/test";

const routes: [string, string][] = [
  ["01-home", "/"],
  ["02-plan", "/plan"],
  ["03-memo", "/memo"],
  ["04-me", "/me"],
  ["05-log", "/log/b7"],
  ["08-stats", "/stats"],
];

for (const [name, url] of routes) {
  test(`shot ${name}`, async ({ page }) => {
    await page.goto(url);
    await page.waitForTimeout(400);
    await page.screenshot({ path: `screenshots/${name}.png` });
  });
}

test("shot 06-quick-record", async ({ page }) => {
  await page.goto("/");
  await page.getByRole("button", { name: "开始记录" }).click();
  await page.waitForTimeout(400);
  await page.screenshot({ path: "screenshots/06-quick-record.png" });
});

test("shot 07-ai-sheet", async ({ page }) => {
  await page.goto("/");
  await page.getByText("跟 AI 说一句话，生成计划").click();
  await page.waitForTimeout(400);
  await page.screenshot({ path: "screenshots/07-ai-sheet.png" });
});
