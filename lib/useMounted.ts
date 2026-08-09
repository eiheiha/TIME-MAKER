"use client";

import { useEffect, useState } from "react";

// 仅在客户端挂载后返回 true，用于避免 SSR/CSR 日期类不一致
export function useMounted(): boolean {
  const [m, setM] = useState(false);
  useEffect(() => setM(true), []);
  return m;
}
