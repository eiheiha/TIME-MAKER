// 客户端调用：把用户的自备 Key + 消息发到本项目自己的 /api/ai 代理，
// 由服务端转发到 DeepSeek / 通义千问，避免浏览器 CORS 问题。
// Key 只在本机 localStorage，这里仅随请求带到自己的服务端代理，不落库。

import { resolveProvider } from "./ai-models";

export interface AIMsg {
  role: "system" | "user" | "assistant";
  content: string;
}

export class AIError extends Error {}

export async function callAI(opts: {
  provider: string;
  key: string;
  messages: AIMsg[];
  system?: string;
  temperature?: number;
  maxTokens?: number;
  signal?: AbortSignal;
}): Promise<string> {
  const res = await fetch("/api/ai", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      provider: opts.provider,
      key: opts.key,
      system: opts.system,
      messages: opts.messages,
      temperature: opts.temperature ?? 0.7,
      maxTokens: opts.maxTokens ?? 1500,
    }),
    signal: opts.signal,
  });

  const data = await res
    .json()
    .catch(() => ({ error: `网络错误 (HTTP ${res.status})` }));

  if (!res.ok) {
    throw new AIError(data?.error || `请求失败 (HTTP ${res.status})`);
  }
  return data?.text || "";
}

export function providerLabel(provider?: string): string {
  return resolveProvider(provider).label;
}
