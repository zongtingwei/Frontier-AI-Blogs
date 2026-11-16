---
article_id: 5511d8eb378c3bf05df4
source_content_hash: 9ff5ecc9cf32977066c4fa23f3927dff9cbc95236335284704f5012944238a22
generated_at: '2026-11-16T11:42:22+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 9ff5ecc9cf32977066c4
source_anchor: Admins can create data protection rules to flag sensitive information
  from leaving your organization
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:42:22+00:00'
  source_content_hash: 9ff5ecc9cf32977066c4fa23f3927dff9cbc95236335284704f5012944238a22
  reading_scope: full_text
---

# Gmail Beta 数据保护规则

博客介绍 Gmail 首先以 Beta 形式提供数据丢失防护规则，可扫描邮件正文、标题、头信息及附件，并使用预定义或自定义检测器识别敏感信息。违规邮件可被阻止、隔离待审或仅记录审计事件；规则可按域、组织部门或群组配置，并在 Alert Center、安全信息中心和调查工具中追踪。

**阅读价值：**适合管理员在 Gmail、Drive 和 Chat 中统一设计敏感数据策略，先用 Audit only 观察规则影响，再决定是否阻止或隔离邮件，并开展事件调查。

**证据与限制：**功能当时仅向指定 Enterprise、Education、Frontline 和 Cloud Identity Premium 客户开放，处于 Beta，采用异步扫描；博客说明的同步发送时扫描尚在开发中。

[原文](https://workspaceupdates.googleblog.com/2024/04/gmail-data-protection-rules-beta.html)
