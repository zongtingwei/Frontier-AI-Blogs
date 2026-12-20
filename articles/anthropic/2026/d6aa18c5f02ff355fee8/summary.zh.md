---
article_id: d6aa18c5f02ff355fee8
source_content_hash: f091c8caf24124f8e095b13cde538bf29b4a91d1641eccaa1500c87f96cb9ce3
generated_at: '2026-12-20T01:20:45+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f091c8caf24124f8e095
source_anchor: block research on pretraining, the first stage of building large language
  models (LLMs)
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-20T01:20:44+00:00'
  source_content_hash: f091c8caf24124f8e095b13cde538bf29b4a91d1641eccaa1500c87f96cb9ce3
  reading_scope: full_text
---

# Anthropic 宣布扩展对 Claude 用于 AI 研究的防护措施

Anthropic 博客介绍两项措施：自下一个 Opus 模型起，阻止 LLM 预训练数据、分词器、架构、优化器和 scaling 相关研究，所有模型规模均适用；同时对公开发布模型的训练方式做调整，限制各新模型在预训练方法、架构和 kernel 方面的进步速度，目标是防止模型能力显著超过 Claude Opus 5.5。拦截对用户可见，被拦截工作可回退到较早的 Claude 模型；内部研究模型不受这些限制。官方解释原因包括危险模型扩散、进展超出人类控制以及算法外泄可能缩小与中国的差距。

**阅读价值：**了解 Anthropic 对 AI 研究能力限制的具体范围、回退机制与训练层面限制的区别，以及官方对 compute multiplier 扩散风险的论证，可用于评估此类防护对科研用户的影响。

**证据与限制：**博客承认拦截不完美，可能误伤合法研究尤其与 LLM 训练相关的工作；训练限制的效果与副作用主要基于官方自报的内部评测，未经独立验证；所述措施均为自愿性安排。

[原文](https://www.anthropic.com/news/expanding-safeguards-ai-research)
