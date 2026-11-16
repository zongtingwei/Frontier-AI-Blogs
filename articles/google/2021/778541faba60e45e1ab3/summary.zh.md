---
article_id: 778541faba60e45e1ab3
source_content_hash: ebbc2e150def99df5cddf4122264d2fe3edfd5601534fdba2d13d97104371431
generated_at: '2026-11-16T11:52:41+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: ebbc2e150def99df5cdd
source_anchor: there’s also a new option to specify a list of OAuth IDs
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:39+00:00'
  source_content_hash: ebbc2e150def99df5cddf4122264d2fe3edfd5601534fdba2d13d97104371431
  reading_scope: full_text
---

# Gmail IMAP 管理员控制功能增强

博客介绍管理员可在管理控制台中分别启用 Gmail IMAP 和 Gmail POP，并按应用粒度控制 IMAP 访问。新增 OAuth ID 白名单选项，指定用户允许使用的 IMAP 客户端；默认允许所有 IMAP 客户端，且仅支持 OAuth 的客户端可被限制。该功能默认关闭，可在域或组织部门级别启用，2021年3月2日起逐步推出。

**阅读价值：**管理员可据此收紧或细化邮件客户端的 IMAP/POP 访问策略，例如只允许设备默认邮件应用，降低未授权客户端接入风险。

**证据与限制：**功能默认关闭，需管理员手动启用；仅支持 OAuth 的 IMAP 客户端才能被限制；面向特定 Google Workspace 和 G Suite 版本，Google Workspace Essentials 客户不可用；最终用户无独立设置项。

[原文](https://workspaceupdates.googleblog.com/2021/03/enhanced-admin-controls-for-gmail-imap.html)
