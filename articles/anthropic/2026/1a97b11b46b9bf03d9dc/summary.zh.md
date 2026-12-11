---
article_id: 1a97b11b46b9bf03d9dc
source_content_hash: ec50c08c0ee167d1fce562c81641ed08e9883d91b99a3736e34f7c2f93790c24
generated_at: '2026-12-11T03:01:05+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: ec50c08c0ee167d1fce5
source_anchor: Owners on Team and Enterprise plans can now choose which GitHub organizations
  and personal accounts
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-11T03:01:04+00:00'
  source_content_hash: ec50c08c0ee167d1fce562c81641ed08e9883d91b99a3736e34f7c2f93790c24
  reading_scope: full_text
---

# Owner 可限制 Claude Code 网页版关联的 GitHub 账户

博客当时介绍，Team 和 Enterprise 计划的 Owner 可指定哪些 GitHub 组织及个人账户能够关联其 Claude 组织，使网页版 Claude Code 仅关联获准账户。可在 Organization settings > Git providers 中启用该设置，更多说明见 Claude Code 发布说明。

**阅读价值：**帮助组织按允许清单约束 GitHub 身份关联，收紧网页版 Claude Code 的账户接入范围。

**证据与限制：**设置当时默认关闭，需要 Owner 主动开启；原文所述控制对象是网页版 Claude Code 的账户关联。

[原文](https://claude.com/changelog/github-org-link-limits)
