---
article_id: 0e0a9516f65b5afb9597
source_content_hash: b2e9963490e677e92e302cf50fae13e37641e2d283eab14d640a855a2a16caa5
generated_at: '2026-11-16T12:44:43+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: b2e9963490e677e92e30
source_anchor: up to 20 named quarantines may be set up with unique quarantine criteria
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:42+00:00'
  source_content_hash: b2e9963490e677e92e302cf50fae13e37641e2d283eab14d640a855a2a16caa5
  reading_scope: full_text
---

# Google Apps 管理员邮件隔离功能：入站和出站邮件审核

博客介绍当时推出的管理员隔离功能，允许管理员对满足特定条件（如主题包含 'confidential'）的域内邮件流量进行审核。被隔离邮件不会送达收件人，而出现在管理员的隔离审查界面，管理员可选择允许投递、拒绝投递（附或不附拒绝通知）或不处理；未处理的邮件 30 天后过期删除。可设置最多 20 个具名隔离区，通过邮件流策略（内容合规、不良内容等）分类邮件。

**阅读价值：**企业管理员可据此设计邮件审核策略，配置多个隔离区并对敏感或可疑邮件执行人工审查。

**证据与限制：**功能描述基于 2015 年官方博客，具体配置步骤需参考当时的 Help Center 文档，当前行为可能已变化。

[原文](https://workspaceupdates.googleblog.com/2015/02/admin-quarantine-for-inbound-and.html)
