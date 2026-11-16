---
article_id: 1dda70254a62ea459bdb
source_content_hash: 4624e6f8046e2e47a28f95aba8545af62ca2f0a0e8756aba01b1e296c9c342b9
generated_at: '2026-11-16T12:42:45+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 4624e6f8046e2e47a28f
source_anchor: you must copy any existing Mail holds (that apply to messages in classic
  Hangouts)
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:44+00:00'
  source_content_hash: 4624e6f8046e2e47a28f95aba8545af62ca2f0a0e8756aba01b1e296c9c342b9
  reading_scope: full_text
---

# Google Vault 新增将 Gmail 保留规则一键复制到 Hangouts Chat

博客介绍自 2019 年 4 月 16 日起，邮件保留规则和诉讼保留将不再保护 classic Hangouts 聊天消息，改由 Hangouts Chat 的规则同时保护 classic Hangouts 与 Chat 消息。Vault 新增“Copy holds to Hangouts Chat”功能，管理员可选中多条 Mail hold 一键复制；Vault API 也支持批量复制。

**阅读价值：**Vault 管理员可在截止日期前快速迁移保留规则，避免 classic Hangouts 消息失去保留保护。

**证据与限制：**Hangouts Chat 不支持基于日期范围或搜索词的保留规则，这些条件不会被复制；可选择扩展到房间中相关用户的会话；2019 年 2 月 20 日全面推出，默认开启，仅限含 Vault 许可的版本。

[原文](https://workspaceupdates.googleblog.com/2019/02/copy-your-gmail-holds-to-Chat-in-vault.html)
