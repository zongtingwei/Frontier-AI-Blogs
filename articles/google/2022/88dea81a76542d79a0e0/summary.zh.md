---
article_id: 88dea81a76542d79a0e0
source_content_hash: 081be255ae85f922f2f0565273b9fac29f163c8b8e3ce503129bb52765ef2013
generated_at: '2026-11-16T12:44:40+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 081be255ae85f922f2f0
source_anchor: On October 1, 2022, Microsoft will begin to remove the ability to use
  Basic authentication in Exchange Online
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:44:40+00:00'
  source_content_hash: 081be255ae85f922f2f0565273b9fac29f163c8b8e3ce503129bb52765ef2013
  reading_scope: full_text
---

# Calendar Interop 需升级至 OAuth 2.0

博客说明，Microsoft 将从 2022 年 10 月 1 日起开始移除 Exchange Online 中 Exchange Web Services 的基本身份验证，这会影响使用 Microsoft 365 基本身份验证运行 Calendar Interop 的 Workspace 客户。为继续让 Microsoft Exchange 与 Google Calendar 互通，管理员需要在期限前改用 OAuth 2.0。Calendar Interop 可让两套系统查看彼此的忙闲状态和会议室等日历资源。

**阅读价值：**使用 Microsoft 365 Exchange Online 与 Google Calendar 互操作的管理员可据此安排 OAuth 2.0 配置和迁移检查，并参考帮助中心步骤完成设置。

**证据与限制：**该变更仅影响 Microsoft Exchange Online（Microsoft 365）实现；使用本地部署 Exchange 的组织无需采取行动。终端用户没有可配置此功能的设置，公告只针对使用基本身份验证的 Calendar Interop 场景。

[原文](https://workspaceupdates.googleblog.com/2022/08/upgrade-to-oauth-2.0-to-continue-using-calendar-interop-october-1-2022.html)
