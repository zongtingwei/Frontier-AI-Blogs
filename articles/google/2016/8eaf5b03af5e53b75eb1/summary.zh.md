---
article_id: 8eaf5b03af5e53b75eb1
source_content_hash: 949b772c94c5c05b78420ca7cdd2cdc5a642e24c0b750a067ffbaa253abd8d1e
generated_at: '2026-11-16T12:44:01+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 949b772c94c5c05b7842
source_anchor: Google Drive will no longer store a 'courtesy copy' in the mailbox
  of the sender
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:00+00:00'
  source_content_hash: 949b772c94c5c05b78420ca7cdd2cdc5a642e24c0b750a067ffbaa253abd8d1e
  reading_scope: full_text
---

# Google Drive 通知邮件改进预告：配合 Gmail 智能主机

博客预告自2016年11月28日起，Google Drive 分享通知邮件的发送方式将有小幅改动：Drive 不再在发件人邮箱中存留“礼节副本”，改由 Gmail 全面邮件存储功能将副本放入发件人的已发送文件夹；使用智能主机的用户可通过外发网关捕获和投递这些邮件。发件人字段、邮件头字段及请求访问通知行为均保持不变。

**阅读价值：**帮助使用 Gmail 高级智能主机或外发网关的 G Suite 管理员预判邮件归档与过滤行为的变化，并改用内容合规规则或发送路由规则路由 Drive 通知。

**证据与限制：**为变更预告性质，具体以正式发布为准；对不使用智能主机的普通用户无可感知变化。

[原文](https://workspaceupdates.googleblog.com/2016/11/pre-announcement-drive-sharing.html)
