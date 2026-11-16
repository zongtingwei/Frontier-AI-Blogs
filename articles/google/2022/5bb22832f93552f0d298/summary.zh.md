---
article_id: 5bb22832f93552f0d298
source_content_hash: 45dbd8c59320111031e356fa6b5a96fd7f4bf19e72b32a4467d1fee5ad128f71
generated_at: '2026-11-16T11:47:11+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 45dbd8c59320111031e3
source_anchor: Starting this week, admins can configure multiple role accounts in
  the Calendar Interop Admin console
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:47:11+00:00'
  source_content_hash: 45dbd8c59320111031e356fa6b5a96fd7f4bf19e72b32a4467d1fee5ad128f71
  reading_scope: full_text
---

# Calendar Interop 支持配置多个 Exchange 角色账号

Calendar Interop 查询 Microsoft Exchange 用户空闲状态时，单个 Exchange 角色账号可能因短时间请求过多而达到限制。该更新允许管理员在管理控制台配置多个角色账号，以支持更多请求并提升大规模运行时的稳定性。

**阅读价值：**适合使用 Google Calendar 与 Microsoft Exchange 互操作的组织扩展可用性，并降低单个角色账号达到请求上限的影响。

**证据与限制：**该功能仅适用于使用 Calendar Interop 的 Workspace 客户；使用 Microsoft Office 365 基本认证的组织还需在2022年10月1日前升级到 OAuth 2.0 以保留访问权限。

[原文](https://workspaceupdates.googleblog.com/2022/09/scaling-our-calendar-interop-offering.html)
