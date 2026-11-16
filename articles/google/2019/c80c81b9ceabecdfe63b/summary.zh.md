---
article_id: c80c81b9ceabecdfe63b
source_content_hash: 4c590ac7566262bc612145d7e4a449fd792abe79a9c50233fd70e583c4968b4f
generated_at: '2026-11-16T12:42:47+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 4c590ac7566262bc6121
source_anchor: must reference IDs of previous messages in order to thread
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:46+00:00'
  source_content_hash: 4c590ac7566262bc612145d7e4a449fd792abe79a9c50233fd70e583c4968b4f
  reading_scope: full_text
---

# Gmail 会话视图调整消息串联回规则

博客介绍 Gmail 会话视图的串联回规则变化：在原有条件（回复关系，或同发件人/收件人、同主题、一周内）基础上，新增要求来信的 Reference 标头若存在，必须引用此前消息的 ID 才会串联。此后同发件人同主题的两封邮件若未显式互相引用，将不再被串为一封会话。功能默认开启，2019 年 3 月 29 日起逐步推出。

**阅读价值：**对发送邮件通知系统的开发者有实用参考：说明如何设置相同主题和引用标头以确保通知在 Gmail 中串联，或用不同主题、唯一 References 值避免串联。

**证据与限制：**仅影响开启会话视图的用户；适用于 Gmail 网页版和移动应用；描述的是 2019 年的行为规则。

[原文](https://workspaceupdates.googleblog.com/2019/03/threading-changes-in-gmail-conversation-view.html)
