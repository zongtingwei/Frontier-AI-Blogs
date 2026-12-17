---
article_id: b7441a4969808db0fbc4
source_content_hash: b7aeae2242eeed7a047fcfff8763a076f2148c83c59924af6f63533897295da1
generated_at: '2026-12-17T05:36:34+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: b7aeae2242eeed7a047f
source_anchor: You can now create labels in Gmail with up to 225 characters.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:36:34+00:00'
  source_content_hash: b7aeae2242eeed7a047fcfff8763a076f2148c83c59924af6f63533897295da1
  reading_scope: full_text
---

# Gmail 标签名称上限提升至 225 个字符

博客介绍，当时 Gmail 标签长度上限由 40 个字符提高至 225 个，以满足部分从 Outlook 迁移或通过 IMAP 使用复杂文件夹结构的用户需求。若同时使用 Nested Labels Lab，Gmail 会缩短标签名称以免界面杂乱；创建方式不变，功能面向 Rapid Release、相关四个 Apps 版本及 Gmail 支持的所有语言。

**阅读价值：**可用于理解长标签对迁移和复杂文件夹映射的用途，并核对嵌套标签下的显示处理与历史发布范围。

**证据与限制：**Nested Labels Lab 中会缩短名称，不能据此认为长标签始终完整显示；公告只描述当时的 Rapid Release 功能，未确认当前限制。

[原文](https://workspaceupdates.googleblog.com/2011/04/need-more-characters-for-labels-longer.html)
