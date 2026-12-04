---
article_id: 1fad1ad0c50f28c1c395
source_content_hash: 2d063944517281fb0e069346c193e0a5c15d560d5955e4d76608bc1b50b71a21
generated_at: '2026-12-04T12:15:57+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 2d063944517281fb0e06
source_anchor: The Compliance API's remote session endpoints return transcripts of
  Claude Tag
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:56+00:00'
  source_content_hash: 2d063944517281fb0e069346c193e0a5c15d560d5955e4d76608bc1b50b71a21
  reading_scope: full_text
---

# Compliance API 可返回 Claude Tag 会话记录

博客介绍，Claude Enterprise 组织的 Compliance API 远程会话端点当时以测试版返回 Slack 中发起的 Claude Tag 会话转录，包括自托管 runner 池上的会话，使其可与聊天和 Cowork 会话一并接受合规审查。现有 Compliance Access Key 配合 read:compliance_user_data 权限范围即可使用，无需额外开启功能。由提及触发的会话属于 Claude 的代理而非个人，因此按 user_ids[] 过滤的列表会将其排除。

**阅读价值：**合规团队可把 Slack 中交给 Claude 的内容纳入现有审查流程，并避免误解用户过滤结果的覆盖范围。

**证据与限制：**功能当时仅限 Claude Enterprise 测试版；提及触发的会话不会出现在 user_ids[] 过滤列表中，检索时需另行考虑。

[原文](https://claude.com/changelog/compliance-api-claude-tag)
