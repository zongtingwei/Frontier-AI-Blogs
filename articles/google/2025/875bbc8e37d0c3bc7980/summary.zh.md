---
article_id: 875bbc8e37d0c3bc7980
source_content_hash: 74686698102860e6f2fa0bf95ed58553cd6d78af334976245159d05a329b8385
generated_at: '2026-11-16T11:35:40+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 74686698102860e6f2fa
source_anchor: Additionally, the Graph API allows admins to grant access to Exchange
  calendar data only
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:38+00:00'
  source_content_hash: 74686698102860e6f2fa0bf95ed58553cd6d78af334976245159d05a329b8385
  reading_scope: full_text
---

# Google Calendar 支持通过 Microsoft Graph API 配置 Office 365 互通

博客介绍管理员可用 Microsoft Graph API 配置 Google Calendar 与 Office 365 互通，并建议迁移原有 EWS 配置；文中当时指出微软将于2026年10月1日起停止支持 EWS。新版管理界面支持选择端点、配置域及角色账号，用户忙闲查询与资源预订可共用角色账号，并新增分步排错信息和域与端点对应表；Graph API 还允许将数据访问权限限于 Exchange 日历。

**阅读价值：**为混用 Google 与 Microsoft 日历的组织提供迁移和配置参考，涵盖权限范围、角色账号复用及排错入口。

**证据与限制：**这是当时的产品与迁移公告，不能据此确认当前 EWS 政策或迁移完成情况。更新从2025年5月28日起逐步推出，最长15天；适用于 Business、Enterprise 的 Starter、Standard、Plus，Education Fundamentals、Standard、Plus，Frontline Standard、Plus 及 Nonprofits，最终用户无需操作。

[原文](https://workspaceupdates.googleblog.com/2025/05/calendar-interoperability-microsoft-office-365-with-microsoft-graph-api.html)
