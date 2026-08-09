import { NextRequest, NextResponse } from "next/server";
import { resolveProvider } from "@/lib/ai-models";

// 服务端代理：接收浏览器带来的用户自备 Key，转发到 LLM 服务商。
// 不持久化任何密钥。运行在 Node 运行时以支持原生 fetch。
export const runtime = "nodejs";
export const dynamic = "force-dynamic";

export async function POST(req: NextRequest) {
  const body = await req.json().catch(() => null);
  if (!body || typeof body !== "object") {
    return NextResponse.json({ error: "请求格式错误" }, { status: 400 });
  }

  const { provider, key, system, messages, temperature = 0.7, maxTokens = 1500 } = body;

  if (!key || typeof key !== "string") {
    return NextResponse.json(
      { error: "未配置 API Key，请先在「我的 → AI 模块」粘贴你的自备 Key" },
      { status: 400 }
    );
  }
  if (!Array.isArray(messages) || messages.length === 0) {
    return NextResponse.json({ error: "消息为空" }, { status: 400 });
  }

  const cfg = resolveProvider(provider);

  const payloadMsgs: { role: "system" | "user" | "assistant"; content: string }[] = [];
  if (system) payloadMsgs.push({ role: "system", content: String(system) });
  for (const m of messages) {
    if (m && m.content) {
      payloadMsgs.push({
        role: m.role === "assistant" ? "assistant" : "user",
        content: String(m.content),
      });
    }
  }
  if (payloadMsgs.length === 0) {
    return NextResponse.json({ error: "消息为空" }, { status: 400 });
  }

  try {
    const upstream = await fetch(cfg.endpoint, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${key}`,
      },
      body: JSON.stringify({
        model: cfg.model,
        messages: payloadMsgs,
        temperature: Number(temperature) || 0.7,
        max_tokens: Number(maxTokens) || 1500,
        stream: false,
      }),
    });

    if (!upstream.ok) {
      const txt = await upstream.text();
      let detail = txt.slice(0, 300);
      try {
        const j = JSON.parse(txt);
        detail = j?.error?.message || j?.message || detail;
      } catch {
        /* keep raw */
      }
      return NextResponse.json(
        { error: `${cfg.label} 返回 ${upstream.status}：${detail}` },
        { status: 502 }
      );
    }

    const json = await upstream.json();
    const text: string = json?.choices?.[0]?.message?.content ?? "";
    return NextResponse.json({ text });
  } catch (e: any) {
    return NextResponse.json(
      { error: "调用失败：" + (e?.message || String(e)) },
      { status: 502 }
    );
  }
}
