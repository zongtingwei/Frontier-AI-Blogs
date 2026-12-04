---
article_id: 767ce3b4c47b4be16632
source_content_hash: db38d4944dac59af76f2b572f8cf385ebabb5f1a7b58427fccc0891e6f071dc7
generated_at: '2026-12-04T12:18:23+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: db38d4944dac59af76f2
source_anchor: The Compliance API session endpoints are now generally available for
  Cowork and Claude Code sessions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-04T12:18:23+00:00'
  source_content_hash: db38d4944dac59af76f2b572f8cf385ebabb5f1a7b58427fccc0891e6f071dc7
  reading_scope: full_text
---

# Compliance API 会话记录正式版发布说明

Compliance API 的会话端点正式结束 beta，可用于 Cowork 和 Claude Code 会话，供审计与治理团队作为稳定流程依赖。本地会话端点还以 beta 形式为 Enterprise 组织返回 Claude Science 及 Claude for Microsoft 365（Excel、PowerPoint、Word、Outlook）会话的记录。使用需沿用现有 Compliance Access Key 及 `read:compliance_user_data` 权限范围。

**阅读价值：**审计与治理团队可基于正式版会话端点构建合规流程；Enterprise 组织可在 beta 中通过同一端点获取 Office 与 Claude Science 会话记录用于审查。

**证据与限制：**Cowork 与 Claude Code 会话端点为正式可用；Claude Science 与 Microsoft 365 会话记录仍为 beta，且仅面向 Enterprise 组织。

[原文](https://claude.com/changelog/compliance-api-sessions-out-of-beta)
