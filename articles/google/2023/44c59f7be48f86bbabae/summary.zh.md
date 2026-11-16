---
article_id: 44c59f7be48f86bbabae
source_content_hash: c4702a447bfe718483b9d5fdec2328145b308b26c0d4af0fb6c5f2620f4d5ca0
generated_at: '2026-11-16T11:43:05+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: c4702a447bfe718483b9
source_anchor: When admins select “export linked Drive files”, Vault will look for
  Drive hyperlinks in the body
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:43:04+00:00'
  source_content_hash: c4702a447bfe718483b9d5fdec2328145b308b26c0d4af0fb6c5f2620f4d5ca0
  reading_scope: full_text
---

# Google Vault可导出 Gmail 中超链接的 Drive 内容

博客介绍从 2023 年 12 月 8 日起，Vault 管理员在导出 Gmail 数据时可启用“导出关联的 Drive 文件”。Vault 会查找邮件正文中的 Drive 超链接，并将找到的文件创建为单独导出，且在 Export 标签页中与对应的 Gmail 导出关联显示。

**阅读价值：**这可减少管理员手动查找和提取邮件中链接文件的工作，便于保留、检索和导出相关 Workspace 数据。

**证据与限制：**功能适用于支持 Vault 的指定 Google Workspace 版本或 Vault 加购许可；仅处理邮件正文中的 Drive 超链接，博客未说明对其他链接类型的支持。

[原文](https://workspaceupdates.googleblog.com/2023/12/google-vault-export-hyperlinked-drive-content-from-gmail-messages.html)
