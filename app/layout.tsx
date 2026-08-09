import type { Metadata, Viewport } from "next";
import "./globals.css";
import Sprite from "@/components/Sprite";
import Providers from "@/components/providers";
import AppFrame from "@/components/AppFrame";
import PWARegister from "@/components/PWARegister";

export const metadata: Metadata = {
  title: "时间创作家 · 时间日志",
  description: "TIME MAKER — 时间日志 + 扩展层（考公计划助手）",
};

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  maximumScale: 1,
  themeColor: "#FDF7F1",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="zh-CN">
      <body>
        <Sprite />
        <Providers>
          <AppFrame>{children}</AppFrame>
        </Providers>
        <PWARegister />
      </body>
    </html>
  );
}
