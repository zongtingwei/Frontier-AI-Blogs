---
article_id: e6c8f788264810bba177
source_content_hash: 3a986b3710efb8134bfdde908096178a902883ba638a877544a00c5554d9819b
generated_at: '2026-11-16T11:52:32+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 3a986b3710efb8134bfd
source_anchor: type “/” in the message line to reveal a list of functions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:32+00:00'
  source_content_hash: 3a986b3710efb8134bfdde908096178a902883ba638a877544a00c5554d9819b
  reading_scope: full_text
---

# Google Chat 机器人新增斜杠命令和对话框功能

官方当时为 Google Chat 机器人新增两项功能：斜杠命令让用户输入“/”即可显示可用机器人的功能列表，便于发现和调用；对话框（Dialogs）允许开发者构建可视化界面，以结构化格式收集用户输入，提高数据格式的准确性。两项功能当时已对所有用户开放。

**阅读价值：**终端用户可通过斜杠命令快速发现机器人功能；开发者可参考开发者博客了解如何为 Chat 机器人添加对话框和斜杠命令；管理员无需额外操作，斜杠命令默认可用。

**证据与限制：**对话框仅在开发者为其机器人实现后才默认可用；功能可用性取决于用户可访问的机器人；文中未提供具体开发代码示例。

[原文](https://workspaceupdates.googleblog.com/2021/07/slash-commands-and-dialogs-now.html)
