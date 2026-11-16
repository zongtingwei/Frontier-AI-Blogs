---
article_id: 8ff97080c87b5a7c862b
source_content_hash: 02791fb6fbf7fc086c8c3bc910e2e12731d68eb004f12b5c7c6a5e6c3a47f3ff
generated_at: '2026-11-16T12:41:13+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 02791fb6fbf7fc086c8c
source_anchor: Trusted domains for Chat allows you to limit external chat to only
  users in domains
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:12+00:00'
  source_content_hash: 02791fb6fbf7fc086c8c3bc910e2e12731d68eb004f12b5c7c6a5e6c3a47f3ff
  reading_scope: full_text
---

# Google Chat可将外部消息限制到可信域名

博客介绍 Trusted domains for Chat，管理员可将组织的外部聊天限制为指定可信域名，也可为不同组织单位设置不同政策。该设置只信任这些域名中由域管理的账号，经过电子邮件验证的消费者账号不会被视为可信账号。

**阅读价值：**帮助管理员按组织或组织单位控制外部聊天范围，支持与必要外部协作者沟通并减少不期望的外部聊天。

**证据与限制：**功能由管理员在 Chat 管理设置中启用，终端用户没有单独设置。博客未说明具体匹配、例外或审计行为；2021年8月18日起分批推出，适用于列出的 Workspace 版本及 G Suite Basic、Business。

[原文](https://workspaceupdates.googleblog.com/2021/08/limit-external-messaging-to-trusted.html)
