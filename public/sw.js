// 时间创作家 PWA Service Worker
// 策略：
//  - 安装时预缓存 App Shell（关键页面 HTML）
//  - 静态资源（/_next/static、图标、字体）：cache-first，命中即返，未命中回源并写入缓存
//  - 导航请求（页面跳转）：network-first，断网时回退缓存的页面
//  - API 请求（/api/*）：不做缓存，直接走网络（AI 调用不能缓存错误响应）

const CACHE = "timemaker-v1";
const APP_SHELL = ["/", "/plan", "/stats", "/me", "/manifest.webmanifest"];

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches
      .open(CACHE)
      .then((cache) => cache.addAll(APP_SHELL))
      .then(() => self.skipWaiting())
      .catch(() => self.skipWaiting())
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches
      .keys()
      .then((keys) =>
        Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k)))
      )
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET") return;

  const url = new URL(req.url);

  // blob URL（如下载备份）交给浏览器原生处理，不经过 SW
  if (url.protocol === "blob:") return;

  // 不缓存 API
  if (url.pathname.startsWith("/api/")) return;

  // 导航请求：network-first，失败用缓存兜底
  if (req.mode === "navigate") {
    event.respondWith(
      fetch(req)
        .then((res) => {
          const copy = res.clone();
          caches.open(CACHE).then((c) => c.put(req, copy));
          return res;
        })
        .catch(() => caches.match(req).then((r) => r || caches.match("/")))
    );
    return;
  }

  // 其余静态资源：cache-first，回源后写入缓存
  event.respondWith(
    caches.match(req).then((cached) => {
      if (cached) return cached;
      return fetch(req)
        .then((res) => {
          if (res && res.status === 200 && (res.type === "basic" || res.type === "default")) {
            const copy = res.clone();
            caches.open(CACHE).then((c) => c.put(req, copy));
          }
          return res;
        })
        .catch(() => cached);
    })
  );
});
