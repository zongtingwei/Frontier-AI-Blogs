---
article_id: a1312e54bd28a28cba89
source_content_hash: 342736051ad23884b623a63bcb2e1a30f82600917fadd0f961311f5ade6efd33
generated_at: '2026-12-15T03:53:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 342736051ad23884b623
source_anchor: 'we developed safety summaries: short, factual notes about earlier
  safety-relevant context'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-15T03:53:26+00:00'
  source_content_hash: 342736051ad23884b623a63bcb2e1a30f82600917fadd0f961311f5ade6efd33
  reading_scope: full_text
---

# ChatGPT 敏感对话上下文识别安全更新

博客介绍 OpenAI 的安全更新，使 ChatGPT 能在单次或跨多次对话中识别逐渐显现的自伤、伤人等风险信号，并在需要时降级处理、拒绝有害细节或引导用户寻求支持。方法包括训练模型利用上下文判断风险，以及引入由安全推理模型生成的短期安全摘要，仅在高风险场景下有限期使用。内部评测显示，长对话中自杀与自伤场景安全响应提升50%、伤人场景提升16%；GPT-5.5 Instant 上跨对话场景伤人提升52%、自杀自伤提升33%。

**阅读价值：**了解对话式 AI 如何利用跨对话安全上下文在不误伤普通对话的前提下识别高风险情形，对设计对话安全系统和安全评估方法有参考价值；安全摘要的生成范围、保留时限和专家参与方式等实现细节可供类似系统借鉴。

**证据与限制：**所有效果数字来自 OpenAI 自设的内部评测，模拟高风险对话，非真实用户数据或临床结果；普通对话质量影响仅基于内部测试。当前工作仅覆盖自伤与伤人场景，生物与网络安全等方向仅为博客提及的未来可能探索。

[原文](https://openai.com/index/chatgpt-recognize-context-in-sensitive-conversations)
