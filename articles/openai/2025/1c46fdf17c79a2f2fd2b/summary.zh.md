---
article_id: 1c46fdf17c79a2f2fd2b
source_content_hash: 6cac62dc6346f9cccd4ce1ccb567890cda9e7e712039bb480c658f85ca2addb5
generated_at: '2026-12-03T01:53:44+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6cac62dc6346f9cccd4c
source_anchor: two open-weight reasoning models available under the Apache 2.0 license
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:53:44+00:00'
  source_content_hash: 6cac62dc6346f9cccd4ce1ccb567890cda9e7e712039bb480c658f85ca2addb5
  reading_scope: full_text
---

# gpt-oss-120b 与 gpt-oss-20b 模型卡

博客介绍 gpt-oss-120b 和 gpt-oss-20b 两款以 Apache 2.0 许可发布的开放权重推理模型，为纯文本模型，支持工具使用、全链式思维、结构化输出和可调推理力度，兼容 Responses API。官方称按 Preparedness Framework 对 gpt-oss-120b 做了能力评估与对抗性微调测试，结论是其未达到生物化学、网络与 AI 自我提升三个类别的 High 门槛。

**阅读价值：**了解这两款开放模型的架构特性（可定制、CoT、结构化输出、推理力度调节）、官方安全评估流程与结论，以及开放权重模型在安全责任上的特殊风险与部署方需自行加防护的说明。

**证据与限制：**安全结论为 OpenAI 自报的评估结果，SAG 审查亦属内部流程，非独立第三方验证；模型卡明确指出开放权重模型被微调绕过防护的风险无法由 OpenAI 撤回或补救，且用户需自行实现系统级防护。

[原文](https://openai.com/index/gpt-oss-model-card)
