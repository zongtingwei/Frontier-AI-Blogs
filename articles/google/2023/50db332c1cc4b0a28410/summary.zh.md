---
article_id: 50db332c1cc4b0a28410
source_content_hash: 76ee23b329871a0d659eae4d338e4d91ece6c2881e05b5ac37348c5b6f96fb3c
generated_at: '2026-11-16T11:43:51+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 76ee23b329871a0d659e
source_anchor: This integration will allow you to link a Sheet with up to 1,500 recipients
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:43:51+00:00'
  source_content_hash: 76ee23b329871a0d659eae4d338e4d91ece6c2881e05b5ac37348c5b6f96fb3c
  reading_scope: full_text
---

# Google Sheets 接入 Gmail 邮件合并

网页版 Gmail 的邮件合并现在可连接 Google Sheets，最多支持1500名收件人，并可把表格数据列作为合并标签。邮件合并取代 multi-send；每位收件人默认有独立退订链接，表格数据必须位于首个工作表，且每天最多1500名收件人或消息。

**阅读价值：**适合根据表格中的姓名及其他字段批量发送个性化邮件，同时保留逐人退订处理。

**证据与限制：**外部收件人权限因 Workspace 版本而异；不能对来自表格的收件人使用抄送或密送，合并标签不能放在主题或链接中。

[原文](https://workspaceupdates.googleblog.com/2023/06/google-sheets-now-integrated-with-gmail.html)
