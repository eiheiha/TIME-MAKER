// 自备 API 服务商配置（仅公开信息，不含任何密钥）。
// 客户端与服务端路由都引用此文件，保证模型/端点一致。

export interface AIModelCfg {
  id: string;
  label: string;
  endpoint: string;
  model: string;
  hint: string;
}

export const AI_PROVIDERS: AIModelCfg[] = [
  {
    id: "deepseek",
    label: "DeepSeek",
    endpoint: "https://api.deepseek.com/chat/completions",
    model: "deepseek-chat",
    hint: "deepseek.com 申请，sk- 开头",
  },
  {
    id: "qwen",
    label: "通义千问",
    endpoint: "https://dashscope.aliyun.com/compatible-mode/v1/chat/completions",
    model: "qwen-plus",
    hint: "阿里云百炼 dashscope.aliyun.com，sk- 开头",
  },
];

export function resolveProvider(p?: string): AIModelCfg {
  const id = (p || "").trim().toLowerCase();
  return AI_PROVIDERS.find((x) => x.id === id) || AI_PROVIDERS[0];
}
