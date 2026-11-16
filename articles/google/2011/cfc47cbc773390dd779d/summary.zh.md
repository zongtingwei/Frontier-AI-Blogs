---
article_id: cfc47cbc773390dd779d
source_content_hash: 5b70b2e722e8c16d887bb57e4124e4a962bd3a81877b95d346a7117c011f8041
generated_at: '2026-11-16T12:46:01+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 5b70b2e722e8c16d887b
source_anchor: This option controls whether a message is marked as read or unread
  when accessed
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:46:01+00:00'
  source_content_hash: 5b70b2e722e8c16d887bb57e4124e4a962bd3a81877b95d346a7117c011f8041
  reading_scope: full_text
---

# Gmail 委托访问新增已读/未读标记选项

官方博客介绍，用户当时在为 Gmail 账户授予委托访问权限时，可新增设置：被委托人打开邮件后是否将其标记为已读。该功能适合经理/助理场景，设置入口在 Gmail 设置的 Accounts 标签下 Grant access 部分；管理员可在控制面板中控制用户是否可用此委托功能。

**阅读价值：**适用于经理与助理共用邮箱的团队，说明如何配置委托访问时的已读行为及管理员管控方式。

**证据与限制：**仅限所列 Google Apps 版本和 Rapid 发布通道，且需管理员未禁用委托访问功能。

[原文](https://workspaceupdates.googleblog.com/2011/10/new-option-when-granting-access-to.html)
