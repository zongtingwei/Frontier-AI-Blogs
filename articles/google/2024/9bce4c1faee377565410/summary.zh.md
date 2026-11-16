---
article_id: 9bce4c1faee377565410
source_content_hash: cb141f4d95c0475e64758fdabcad951ec2ecc978e09ad98d059b1c096f2898bc
generated_at: '2026-11-16T11:39:10+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: cb141f4d95c0475e6475
source_anchor: expanding data classification labels to now include Gmail
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:39:10+00:00'
  source_content_hash: cb141f4d95c0475e64758fdabcad951ec2ecc978e09ad98d059b1c096f2898bc
  reading_scope: full_text
---

# Gmail 开放测试数据分类标签

Google Workspace 将数据分类标签从 Drive 扩展到 Gmail 网页版。管理员可创建或复用标签，将其用于 DLP 条件或自动标记；例如阻止标记为“Internal”的邮件发送给外部收件人，或根据银行卡号等敏感内容自动标记为“Confidential”。

**阅读价值：**用于按组织规则分类邮件、审计共享内容，并结合 DLP 规则阻止或隔离敏感信息外发。

**证据与限制：**当时为 Gmail 网页版开放测试，移动端支持计划后续推出。使用分类标签的 Gmail DLP 规则采用异步扫描，邮件离开发件箱后、投递前才可能被分类、阻止或隔离；Gmail 仅支持 Badged options list 和 Multiple Options list（Single select）字段。

[原文](https://workspaceupdates.googleblog.com/2024/11/open-beta-data-classification-labels-gmail.html)
