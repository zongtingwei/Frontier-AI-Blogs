---
article_id: 548481cfadde2f225113
source_content_hash: d3ca3f3eefd18a61738fa324d5fc56271914a8b5d21a2f0a6bdfa8a33fa6547c
generated_at: '2026-11-16T11:42:28+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: d3ca3f3eefd18a61738f
source_anchor: Beginning today, admins can migrate encrypted emails from other services
  like Microsoft 365, Microsoft Exchange, or Virtu
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:42:28+00:00'
  source_content_hash: d3ca3f3eefd18a61738fa324d5fc56271914a8b5d21a2f0a6bdfa8a33fa6547c
  reading_scope: full_text
---

# 将现有加密邮件安全迁移到 Gmail 客户端加密

管理员可把 Microsoft 365、Microsoft Exchange 或 Virtru 等服务中的加密邮件迁移到 Gmail 客户端加密（CSE）的 S/MIME 格式。系统支持导入其他邮件服务的 S/MIME 邮件，Virtru 用户可用迁移工具处理 Vault 或 Takeout 的纯文本归档，其他纯文本邮件归档也可批量导入为 S/MIME；工具支持 Windows、Mac、Linux 以及 PST 和 Mbox。

**阅读价值：**适合需要集中迁移敏感邮件归档的组织，用批量导入方式保留 S/MIME 格式并衔接 Gmail CSE 的隐私和合规流程。

**证据与限制：**该功能面向 Enterprise Plus、Education Standard 和 Education Plus。Microsoft 365 或 Exchange 迁移时，证书必须与 Microsoft 服务中的证书相同，并需先为用户配置 Gmail API、Gmail CSE 和相应证书；网页和 Android 当时已可用，iOS 仍在延长发布。

[原文](https://workspaceupdates.googleblog.com/2024/03/migrate-existingencrypted-messages-to-Gmail-CSE.html)
