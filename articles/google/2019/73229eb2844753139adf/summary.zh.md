---
article_id: 73229eb2844753139adf
source_content_hash: 6878784613603b62b06d0f290b09376f5c93d827dd4a0bd11561dbda5d54f384
generated_at: '2026-11-16T12:42:23+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 6878784613603b62b06d
source_anchor: select the emails and then from the overflow (three-dot) menu select
  “Forward as attachment”
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:22+00:00'
  source_content_hash: 6878784613603b62b06d0f290b09376f5c93d827dd4a0bd11561dbda5d54f384
  reading_scope: full_text
---

# Gmail 支持将邮件作为附件发送

博客介绍 Gmail 新增“将邮件作为附件发送”功能：用户可在撰写窗口拖放邮件，或选中多封邮件后从三点菜单选择“Forward as attachment”，无需先下载即可将邮件附于新邮件中。附件为 .eml 文件，数量不限，点击后在新的窗口打开，适合将同一主题的多封邮件附一封汇总邮件发送。

**阅读价值：**需要向收件人转发某一主题的多封相关邮件并附说明时，可用此功能一次汇总发送，收件人可在其邮件客户端中直接打开附件。

**证据与限制：**该功能逐步发布，以三点菜单中出现“Forward as attachment”为准；Rapid Release 域自2019年12月9日、Scheduled Release 域自2020年1月13日（博客2019年12月12日更新后调整）起逐步发布（最多15天）；默认开启，管理员无需操作。

[原文](https://workspaceupdates.googleblog.com/2019/12/forward-emails-as-attachments.html)
