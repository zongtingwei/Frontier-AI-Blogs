---
article_id: ee7d788615a17e3a9e9f
source_content_hash: 6a55dd1794613cec4fe8905ecc058ea710f963e58f11c6bde0f1e53b950c61f9
generated_at: '2026-12-04T12:17:31+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 6a55dd1794613cec4fe8
source_anchor: Pricing is unchanged at $5 per million input tokens and $25 per million
  output tokens.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:30+00:00'
  source_content_hash: 6a55dd1794613cec4fe8905ecc058ea710f963e58f11c6bde0f1e53b950c61f9
  reading_scope: full_text
---

# Claude Opus 4.8 发布及开发者参数变化

博客介绍，Claude Opus 4.8（claude-opus-4-8）相较 Opus 4.7 提升编程、推理、智能体能力和实际知识工作，价格仍为每百万输入/输出 token 5/25 美元。Claude API、Amazon Bedrock 和 Google Cloud 默认上下文为 100 万 token，Microsoft Foundry 为 20 万，输出最高 12.8 万；effort 默认 high，最低可缓存提示长度降至 1,024 token。claude.ai 与 Cowork 新增面向所有方案的 effort 控件，非默认 temperature、top_p 或 top_k 仍返回 400 错误。

**阅读价值：**开发者可据此核算调用成本、上下文与输出容量，并调整缓存、effort 和采样参数设置。

**证据与限制：**能力提升是官方更新中的定性表述，原文未给评测结果；上下文上限因平台而异，非默认采样参数会报错。

[原文](https://claude.com/changelog/claude-opus-4-8)
