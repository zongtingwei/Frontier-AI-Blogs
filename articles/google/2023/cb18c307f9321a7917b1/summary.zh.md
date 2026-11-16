---
article_id: cb18c307f9321a7917b1
source_content_hash: 6a5f51c5bf428d4e4c65daeeb63f8d3abb2a179ae7341ddfc6f84c3340b9d4f6
generated_at: '2026-11-16T11:46:28+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 6a5f51c5bf428d4e4c65
source_anchor: When using client-side encryption for Calendar events, your event description,
  attachments
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:46:27+00:00'
  source_content_hash: 6a5f51c5bf428d4e4c65daeeb63f8d3abb2a179ae7341ddfc6f84c3340b9d4f6
  reading_scope: full_text
---

# Google Calendar 客户端加密正式可用

博客宣布 Google Calendar 客户端加密面向符合条件的 Workspace 版本正式可用，并增加 Key Migration 和 Google Takeout 支持。启用后，日历事件的描述、附件和 Meet 数据对 Google 服务器不可解密，客户控制加密密钥和访问密钥的身份服务；标题、时间和访客等项目仍使用标准加密。移动端客户端加密当时仍处于 beta。

**阅读价值：**适合处理敏感日历内容、数据主权或合规要求的组织，用于控制密钥和身份服务，并按事件选择加密范围。

**证据与限制：**该功能仅面向 Enterprise Plus、Education Plus 和 Education Standard，默认关闭且需管理员启用；移动端当时为 beta。博客说明的是加密设计和适用范围，不构成对特定法规合规结果的保证。

[原文](https://workspaceupdates.googleblog.com/2023/02/client-side-encryption-google-calendar.html)
