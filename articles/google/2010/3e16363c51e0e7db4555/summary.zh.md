---
article_id: 3e16363c51e0e7db4555
source_content_hash: e925d08eb4aa3054ea961d6c36f804cbed46b4fe30c3e7734879dfefdf2b179e
generated_at: '2026-11-16T12:46:35+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: e925d08eb4aa3054ea96
source_anchor: When a user switches to unthreaded view, messages are no longer grouped
  together into a conversation
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:46:34+00:00'
  source_content_hash: e925d08eb4aa3054ea961d6c36f804cbed46b4fe30c3e7734879dfefdf2b179e
  reading_scope: full_text
---

# Gmail 非会话视图向所有 Google Apps 用户开放

博客介绍 Gmail 用户现可在会话视图和传统的按单封邮件显示的非会话视图之间切换；切换后邮件不再按会话分组，每封邮件在收件箱中单独显示，收件箱仍按时间倒序排列。此前该功能仅对管理员勾选“enable pre-release features”的域开放，现面向所有 Google Apps 域开放。设置入口在 Gmail Settings 的“Conversation View”部分。注意：Gmail 移动网页版和 Gmail Mobile Client 仍为会话式，但 Blackberry、Windows Mobile、iPhone 或 Android 设备可通过原生邮件客户端配合 Google 同步工具实现非会话视图。

**阅读价值：**用户和管理员可了解如何开启/关闭会话视图，以及移动端各平台当时支持该功能的条件。

**证据与限制：**移动网页版和 Gmail Mobile Client 当时仍保持会话式；原生邮件客户端方案依赖 Google 同步工具，为当时状态。

[原文](https://workspaceupdates.googleblog.com/2010/10/unthreaded-conversation-view-in-gmail.html)
