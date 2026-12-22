---
article_id: cec664ed8f1521a9f95b
source_content_hash: 53218b5373b39f4137caac14d4330b60f63b534e5c62fd4cc405e9747352759b
generated_at: '2026-12-22T05:56:52+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 53218b5373b39f4137ca
source_anchor: Thinking can't be turned off on Claude Sonnet 5.6, which is a breaking
  change
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:56:52+00:00'
  source_content_hash: 53218b5373b39f4137caac14d4330b60f63b534e5c62fd4cc405e9747352759b
  reading_scope: full_text
---

# Claude Sonnet 5.6 思考功能常开及 API 迁移说明

官方变更日志说明 Claude Sonnet 5.6 无法关闭 Thinking，相比 Sonnet 5.5 属破坏性变更。将 thinking.type 设为 between_tools 的请求会返回 400 错误，应用需在切换到 Sonnet 5.6 前改为 adaptive，由 Claude 自行决定推理量。思考按输出 token 计费，可通过 output_config.effort 设置更低 effort 级别以减少用量。

**阅读价值：**帮助使用 between_tools 设置的开发者在迁移到 Sonnet 5.6 前识别破坏性变更并调整 API 参数，避免请求报错；同时了解按 effort 级别控制思考 token 消耗的成本控制方法。

**证据与限制：**内容为该版本变更日志的信息，仅涉及 Sonnet 5.6 的思考行为与迁移要求；effort 级别与 adaptive 模式的实际效果未在文中给出量化数据。

[原文](https://claude.com/changelog/claude-sonnet-5-6-thinking-always-on)
