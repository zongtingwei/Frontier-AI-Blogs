---
article_id: a5e53d7f14805e2ac683
source_content_hash: ff2482045bc448fab8917a1d318211cd241f868ef04431bb20b95faa483c8c62
generated_at: '2026-11-16T12:44:54+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: ff2482045bc448fab891
source_anchor: the file owner to remove the source file from Drive
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:54+00:00'
  source_content_hash: ff2482045bc448fab8917a1d318211cd241f868ef04431bb20b95faa483c8c62
  reading_scope: full_text
---

# Gmail 可将 Drive 文件作为附件发送

博客介绍Gmail撰写邮件时通过"Insert files using Drive"新增附件选项：选择文件后点击附件按钮即可作为附件发送，文件所有者之后可从Drive删除源文件而不影响收件人访问；插入Drive链接仍为默认方式。此功能仅适用于非Drive原生创建的文件（Google Docs、Sheets、Slides等不支持），且Gmail附件有25MB限制。

**阅读价值：**发送者可按需选择链接或附件方式分享Drive文件，理解各自适用文件类型与大小限制。

**证据与限制：**不适用于Docs、Sheets、Slides等Drive原生文件；附件上限25MB；Rapid release先行，Scheduled release当时计划于2015年1月初推出。

[原文](https://workspaceupdates.googleblog.com/2014/12/sharing-drive-files-as-attachments-in.html)
