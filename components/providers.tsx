"use client";

import { useEffect } from "react";
import { useStore } from "@/lib/store";

export default function Providers({ children }: { children: React.ReactNode }) {
  useEffect(() => {
    // 客户端手动水合，避免 SSR/CSR hydration mismatch
    useStore.persist.rehydrate();
    useStore.getState().recoverFocus();
    const t = setInterval(() => useStore.getState().focusTick(), 1000);
    return () => clearInterval(t);
  }, []);
  return <>{children}</>;
}
