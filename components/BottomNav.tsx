"use client";

import { usePathname } from "next/navigation";
import Link from "next/link";
import { useStore } from "@/lib/store";
import Icon from "./Icon";

const TABS = [
  { key: "home", label: "日", icon: "ic-home", href: "/" },
  { key: "plan", label: "计划", icon: "ic-target", href: "/plan" },
  { key: "memo", label: "备忘", icon: "ic-txt", href: "/memo" },
  { key: "stats", label: "统计", icon: "ic-chart", href: "/stats" },
  { key: "me", label: "我", icon: "ic-me", href: "/me" },
];

export default function BottomNav() {
  const pathname = usePathname() ?? "";
  const setSheet = useStore((s) => s.setSheet);

  const active = (href: string) =>
    href === "/" ? pathname === "/" : pathname.startsWith(href);

  return (
    <nav className="tabbar">
      {TABS.slice(0, 2).map((t) => (
        <Link
          key={t.key}
          href={t.href}
          className={`tab ${active(t.href) ? "on" : ""}`}
          aria-label={t.label}
        >
          <Icon name={t.icon} />
          <span>{t.label}</span>
          <span className="dot" />
        </Link>
      ))}

      <button
        className="tab-add"
        aria-label="开始记录"
        onClick={() => setSheet("start")}
      >
        <Icon name="ic-plus" />
        <span>开始</span>
      </button>

      {TABS.slice(2).map((t) => (
        <Link
          key={t.key}
          href={t.href}
          className={`tab ${active(t.href) ? "on" : ""}`}
          aria-label={t.label}
        >
          <Icon name={t.icon} />
          <span>{t.label}</span>
          <span className="dot" />
        </Link>
      ))}
    </nav>
  );
}
