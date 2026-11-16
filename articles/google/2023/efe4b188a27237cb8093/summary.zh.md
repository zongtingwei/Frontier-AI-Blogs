---
article_id: efe4b188a27237cb8093
source_content_hash: 026881c465ac33c2d35e04292566edf2f092b16a60b43a0331bdaab64b70feba
generated_at: '2026-11-16T11:44:30+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 026881c465ac33c2d35e
source_anchor: When using client-side encryption for Calendar events, your event description,
  attachments, and Meet data is encrypted before it reaches Google servers
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:44:30+00:00'
  source_content_hash: 026881c465ac33c2d35e04292566edf2f092b16a60b43a0331bdaab64b70feba
  reading_scope: full_text
---

# Google Calendar 移动端客户端加密正式可用

Google Calendar 移动端客户端加密在符合条件的 Workspace 版本中正式可用，支持 Android 和 iOS。启用后，日历事件描述、附件和 Meet 数据会在到达 Google 服务器前加密，组织可以控制加密密钥及访问密钥的身份服务；事件标题、时间和参与者仍使用标准加密。

**阅读价值：**管理员可为受监管或有数据主权要求的组织配置移动端 Calendar 客户端加密，用户可在创建事件时通过盾牌图标启用加密内容。该设置适合需要控制密钥和身份提供商的日历协作场景。

**证据与限制：**博客说明该功能默认关闭，并且仅面向 Enterprise Plus、Education Standard 和 Education Plus。Android 当时已可用，iOS 从 2023 年 7 月 7 日起分阶段推出；用户必须登录身份提供商，管理员还需为 Android 和 iOS 客户端配置客户端 ID 与重定向 URL。

[原文](https://workspaceupdates.googleblog.com/2023/07/client-side-encryption-for-google-calendar-on-mobile.html)
