---
article_id: 95110972654c043573d9
source_content_hash: 4900dfbd044df05ac1bcbfc913c433e206d4ee4cf51c312136e5cc22e08a6cd9
generated_at: '2026-11-16T12:43:04+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 4900dfbd044df05ac1bc
source_anchor: We're adding new email log events that show information around what
  happens to emails after they are sent or received
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:03+00:00'
  source_content_hash: 4900dfbd044df05ac1bcbfc913c433e206d4ee4cf51c312136e5cc22e08a6cd9
  reading_scope: full_text
---

# G Suite 安全中心新增自定义仪表板图表与邮件投递后事件日志

博客介绍安全中心两项更新：一是可在调查工具中将任意日志事件查询保存为自定义图表并加入安全仪表板，使仪表板聚焦关注内容；二是新增 Gmail 投递后事件日志，记录邮件发出或接收后的打开、标记未读、回复、自动转发、移入回收站、链接点击、附件下载与保存到 Drive 等事件。功能仅面向 G Suite Enterprise 和 Enterprise for Education 版管理员。

**阅读价值：**帮助安全与 IT 管理员定制仪表板监控重点，并在处理 Gmail 安全事件时减少猜测、追踪邮件投递后的实际处理情况。

**证据与限制：**安全中心当时仅向 G Suite Enterprise 和 Enterprise for Education 版本提供；事件日志范围以博客列出的具体事件为准。

[原文](https://workspaceupdates.googleblog.com/2018/12/improve-gsuite-security-center-custom-dashboard-email-logs.html)
