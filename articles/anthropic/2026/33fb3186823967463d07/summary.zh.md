---
article_id: 33fb3186823967463d07
source_content_hash: 79ce6211921f2245cbc6f573b6cc3c710769998037560871e121bd435c1fc05c
generated_at: '2026-12-04T12:16:03+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 79ce6211921f2245cbc6
source_anchor: audit what applies in every Slack channel, including where each setting
  comes from
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:03+00:00'
  source_content_hash: 79ce6211921f2245cbc6f573b6cc3c710769998037560871e121bd435c1fc05c
  reading_scope: full_text
---

# Claude Tag API 支持用代码管理 Slack 设置

博客当时介绍，Claude Tag API 可从自有系统管理 Claude Tag，包括经审批流程逐频道启用 Claude、将配置纳入版本控制，以及审计各 Slack 频道的适用设置及其来源。`/v1/organizations/claude_tag/` 端点当时面向 Claude Enterprise 提供测试版，需使用 `experimental-claude-tag-2026-10-21` 请求头。Primary Owner 在 claude.ai 创建带 `read:claude_tag` 或 `write:claude_tag` 范围的 Admin API key；当时不支持 Claude Console 组织。

**阅读价值：**便于把 Slack 频道配置接入审批、版本控制和审计流程，并追溯每项设置的来源。

**证据与限制：**端点处于测试版且仅限 Claude Enterprise，不适用于 Claude Console 组织；密钥创建和读写操作受所有者身份及权限范围限制。

[原文](https://claude.com/changelog/claude-tag-api)
