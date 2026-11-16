---
article_id: 6c2ee849c95a563f072e
source_content_hash: 68cd45588f962dd832d596fe4109bb2b61e43514242bbeae0d9ebcd9e3833f17
generated_at: '2026-11-16T12:53:39+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 68cd45588f962dd832d5
source_anchor: After February 6, if we still detect abuse after 24 hours
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:53:39+00:00'
  source_content_hash: 68cd45588f962dd832d596fe4109bb2b61e43514242bbeae0d9ebcd9e3833f17
  reading_scope: full_text
---

# 通过自动暂停用户防止SMTP中继滥用

Google宣布，若检测到用户滥用SMTP relay发送垃圾邮件或恶意邮件，并在通知后24小时仍未停止，系统将在2月6日之后自动暂停该用户发送邮件的能力，以保护域名邮件信誉。超级管理员会收到受影响用户名单、排查步骤和修复建议，并可在Admin console重新启用账号，但应先查明垃圾邮件来源。

**阅读价值：**域管理员可据此建立SMTP滥用处置流程，及时定位受影响账号并减少域名信誉损害。

**证据与限制：**博客描述的是当时面向G Suite的自动暂停机制和通知流程，未提供误判率、恢复时长或后续政策变化。

[原文](https://workspaceupdates.googleblog.com/2017/01/protecting-your-domain-reputation-from-smtp-relay-abuse.html)
