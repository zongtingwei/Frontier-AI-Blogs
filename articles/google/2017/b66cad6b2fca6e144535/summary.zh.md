---
article_id: b66cad6b2fca6e144535
source_content_hash: 0b86c1bf728895b44bf2177b47eeb5cef018af06c8341ac6773fb56fe4ead69b
generated_at: '2026-11-16T12:43:38+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 0b86c1bf728895b44bf2
source_anchor: a message’s post-delivery status will be listed in Email Log Search
  results
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:38+00:00'
  source_content_hash: 0b86c1bf728895b44bf2177b47eeb5cef018af06c8341ac6773fb56fe4ead69b
  reading_scope: full_text
---

# Gmail邮件日志搜索新增送达后状态查询

博客介绍G Suite管理员现在可在管理控制台的Email Log Search结果中查看邮件送达后的状态，包括邮件当前位置、是否已读或已删除以及所分配的标签。此前管理员需联系最终用户或搜索其邮箱才能获知送达后状态。针对超过30天的邮件，新增“Older than 30 days”日期范围字段，但该字段仅能检索送达后详情，不提供其他信息。

**阅读价值：**管理员无需联系用户即可帮助查找丢失邮件，可按博客中的帮助中心链接了解如何解读和查看日志结果详情。

**证据与限制：**该功能仅面向管理员，覆盖所有G Suite版本；30天以上邮件只能查送达后详情，送达日志搜索日期范围本身仍限于30天。

[原文](https://workspaceupdates.googleblog.com/2017/09/see-status-of-gmail-message-after-its.html)
