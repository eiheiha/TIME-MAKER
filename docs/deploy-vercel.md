# 部署到 Vercel（逐步说明）

本文件手把手说明如何把「时间创作家 · 时间日志」Next.js 项目部署到 Vercel。
项目已经是 Vercel 就绪状态：`vercel.json` 已配好、`package.json` 脚本齐全、`package-lock.json` 已锁版本，**无需任何环境变量**（AI Key 只存在浏览器 localStorage，不进服务器）。

> ⚠️ 本说明只教你操作，**我不会替你执行 `git push`、登录或绑定账号**。请在你自己电脑上按步骤走。

---

## 0. 前置条件

- 已安装 [Node.js 18+](https://nodejs.org/)（本地开发/CLI 用，Vercel 端会自动用合适版本）。
- 一个 GitHub / GitLab / Bitbucket 账号（推荐 GitHub，导入最顺）。
- 一个 Vercel 账号（用 GitHub 登录最方便，注册免费）。
- 本仓库已 `git init` 并提交（当前分支 `main`，commit `6ffc660`）。

校验本地状态：

```bash
git status          # 应显示 working tree clean
git log --oneline -1 # 应看到 6ffc660 ... 的提交
```

---

## 1. 把代码推到远程仓库（GitHub 为例）

### 1.1 在 GitHub 新建仓库

1. 打开 https://github.com/new
2. Repository name 填 `timemaker`（或你喜欢的名字）
3. 选 **Public** 或 **Private** 均可
4. **不要**勾选 "Add a README / .gitignore / license"（本地已有，避免冲突）
5. 点 **Create repository**

### 1.2 本地连接并推送

GitHub 创建后会给出类似下面的地址，替换成你自己的：

```bash
git remote add origin https://github.com/你的用户名/timemaker.git
git branch -M main            # 确保本地分支叫 main（已是）
git push -u origin main
```

推送成功后在 GitHub 页面能看到 67 个文件。

---

## 2. 方式 A：Vercel 控制台导入（最推荐，零命令行）

1. 打开 https://vercel.com/new
2. 选 **Import Git Repository** → 授权 GitHub → 选中 `timemaker` 仓库 → 点 **Import**
3. 在配置页确认以下项（一般会自动识别，无需改）：

   | 项 | 值 |
   |---|---|
   | Framework Preset | **Next.js** |
   | Build Command | `npm run build` |
   | Output Directory | `.next` |
   | Install Command | `npm install` |
   | Node.js Version | 18.x 或 20.x（默认即可）|

4. **Environment Variables**：**留空**（本项目不需要任何密钥）
5. 点 **Deploy**
6. 等待约 1–2 分钟，出现 🎉 **Congratulations** 即部署成功
7. 点预览链接（如 `https://timemaker-xxx.vercel.app`）即可访问

> 之后每次 `git push` 到 `main`，Vercel 会自动重新部署（Production 分支默认 = main）。

---

## 3. 方式 B：Vercel CLI（适合喜欢命令行的同学）

```bash
npm i -g vercel                 # 安装 CLI（只需一次）
vercel login                    # 浏览器登录，按提示走
cd 项目目录
vercel                          # 首次：按提示选 scope、link 到仓库
vercel --prod                   # 部署到生产域名
```

CLI 会复用 `vercel.json`，无需额外配置。部署完会直接打印生产 URL。

---

## 4. 自定义域名（可选）

1. 在 Vercel 项目页 → **Settings → Domains**
2. 填入你的域名（如 `timemaker.com`），按提示去 DNS 添加 `CNAME` 或 `A` 记录
3. Vercel 自动签发 HTTPS 证书，免费

---

## 5. 本地预览「生产构建」效果（发布前自检）

在推送到 Vercel 之前，可先在本地用生产模式跑一遍，确认和线上一致：

```bash
npm run build     # 生成 .next
npm run start     # 用生产模式启动（默认 http://localhost:3000）
```

打开浏览器验证各页面（日 / 计划 / ＋ / 备忘 / 统计 / 我）与图表正常，再推送。

---

## 6. 常见问题

| 现象 | 原因 / 解决 |
|---|---|
| 构建报 `next: command not found` | 没装依赖：`npm install` 后再部署；或确认 installCommand 是 `npm install` |
| 页面空白 / 数据不显示 | 本项目数据存 localStorage，首次打开为空是正常的；底部「＋记一笔」先记一条就有了 |
| 图表不渲染 | Recharts 依赖客户端渲染；刷新一次即可，无需服务端改动 |
| 部署成功但打开 404 | 确认 Output Directory = `.next`、Framework = Next.js |
| 想重新部署 | 控制台点 **Redeploy**，或重新 `git push` |

---

## 7. 当前项目关键文件速查

- `vercel.json` — 部署配置（framework/build/output/安全响应头）
- `next.config.mjs` — Next 配置（`cleanDistDir: false`）
- `package.json` — 依赖与脚本（dev/build/start/lint/test）
- `app/` — 各页面（App Router）
- `docs/implementation-status.md` — 功能与验证状态（E2E 17/17、构建 8 路由）

部署有任何卡点，把报错贴给我，我帮你定位。
