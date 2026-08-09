import type { MetadataRoute } from "next";

export const dynamic = "force-static";

export default function manifest(): MetadataRoute.Manifest {
  return {
    name: "时间创作家 · 时间日志",
    short_name: "时间创作家",
    description: "TIME MAKER — 时间日志 + 扩展层（考公计划助手）",
    start_url: "/",
    scope: "/",
    display: "standalone",
    background_color: "#FDF7F1",
    theme_color: "#FDF7F1",
    orientation: "portrait",
    categories: ["productivity", "education"],
    icons: [
      { src: "/icon-192.png", sizes: "192x192", type: "image/png", purpose: "any" },
      { src: "/icon-512.png", sizes: "512x512", type: "image/png", purpose: "any" },
      { src: "/icon-maskable-512.png", sizes: "512x512", type: "image/png", purpose: "maskable" },
    ],
  };
}
