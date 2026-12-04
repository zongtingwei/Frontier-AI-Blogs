---
article_id: ca260a09aa3144fae2f7
source_content_hash: 9e114729392642d10de6a4daae63a36cfe641034570ea250538033ae31c62b27
generated_at: '2026-12-04T12:15:53+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 9e114729392642d10de6
source_anchor: Claude Opus 4.5 is now deprecated and retires on the Claude API
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:52+00:00'
  source_content_hash: 9e114729392642d10de6a4daae63a36cfe641034570ea250538033ae31c62b27
  reading_scope: full_text
---

# Claude Opus 4.5 弃用时间表与迁移要求

博客当时公告，Claude Opus 4.5 已弃用，并定于2027年1月22日在 Claude API、Claude Platform on AWS、Google Cloud 上 Anthropic 管理的 Claude Models 及 Microsoft Foundry 退役；AWS 对 Amazon Bedrock 列出的日期为2027年5月23日。平台退役后请求会失败，用户需更换所有自行或管理员配置的模型。Claude API 应将 claude-opus-4-5-20251101 改为 claude-opus-5-5，其他平台使用各自模型 ID，并按迁移指南测试其余变更。

**阅读价值：**可用于建立模型配置清查和迁移清单，按平台核对截止日期，并在退役前完成 API 模型 ID 替换与兼容性测试。

**证据与限制：**Google 管理的 Google Cloud Claude Models 和 Amazon Bedrock 自行制定时间表，日期可能不同；仅替换模型 ID 不能替代迁移指南所列的其他测试。

[原文](https://claude.com/changelog/claude-opus-4-5-is-deprecated)
