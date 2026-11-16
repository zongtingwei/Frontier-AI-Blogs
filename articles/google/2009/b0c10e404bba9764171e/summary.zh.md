---
article_id: b0c10e404bba9764171e
source_content_hash: 428867a108c13f0f86c677a4eb043fffaa041bdacb0edf50446062269692d86f
generated_at: '2026-11-16T13:01:05+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 428867a108c13f0f86c6
source_anchor: when you mark it as unread, Gmail will only mark as unread the messages
  in that conversation that were unread
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:01:05+00:00'
  source_content_hash: 428867a108c13f0f86c677a4eb043fffaa041bdacb0edf50446062269692d86f
  reading_scope: full_text
---

# Gmail“标记为未读”更新

博客介绍 Gmail 对会话执行“标记为未读”时的新行为：如果会话打开前已包含未读邮件，Gmail 只会重新标记这些原本未读的邮件，而不会把打开后已读的邮件一并标记为未读。操作路径是选择邮件，点击“More actions”，再选择“Mark as unread”。

**阅读价值：**适合阅读长会话后保留原始未读位置，便于返回处理尚未查看的消息。

**证据与限制：**这是当时的 Gmail 功能说明，覆盖 Standard、Premier、Education 和 Partner Edition；原文未说明其他客户端或后续界面变化。

[原文](https://workspaceupdates.googleblog.com/2009/03/gmail-as-unread-update.html)
