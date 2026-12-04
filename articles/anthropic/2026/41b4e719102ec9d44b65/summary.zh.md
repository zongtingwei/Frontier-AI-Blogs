---
article_id: 41b4e719102ec9d44b65
source_content_hash: 958b708921a26ab1bcf7f26dafc59ad475c7995009cf4be937429f9aeb45c020
generated_at: '2026-12-04T12:16:16+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 958b708921a26ab1bcf7
source_anchor: Calls to `claude-sonnet-4-5-20250929` or `claude-sonnet-4-5` return
  an error
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:16+00:00'
  source_content_hash: 958b708921a26ab1bcf7f26dafc59ad475c7995009cf4be937429f9aeb45c020
  reading_scope: full_text
---

# Claude Sonnet 4.5 已在 Claude API 退役

博客称，Claude Sonnet 4.5 已在 Claude API 退役，调用 `claude-sonnet-4-5-20250929` 或 `claude-sonnet-4-5` 会返回错误，仍使用这些 ID 的应用将停止工作，直至修改模型。官方当时建议迁移到 Claude Sonnet 5.5，将请求模型改为 `claude-sonnet-5-5`，并按迁移指南完成其他改动。

**阅读价值：**帮助 API 用户识别失效模型 ID，并明确替代模型及迁移步骤，避免应用持续报错。

**证据与限制：**Amazon Bedrock 和 Google Cloud 上由 Google 管理的 Claude Models 自行制定时间表，相关日期可能不同。

[原文](https://claude.com/changelog/claude-sonnet-4-5-retired)
