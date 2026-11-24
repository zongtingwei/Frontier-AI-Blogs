---
article_id: d80ffcfcdbe76a5f09ed
source_content_hash: 05ee616253f272c2523ae007a74acd33d2cce32ebf4a7359712978c0e8d897aa
generated_at: '2026-11-24T06:03:34+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 05ee616253f272c2523a
source_anchor: Agents and apps in Google Chat can now send messages formatted with
  tables and headings
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:03:34+00:00'
  source_content_hash: 05ee616253f272c2523ae007a74acd33d2cce32ebf4a7359712978c0e8d897aa
  reading_scope: full_text
---

# Google Chat 应用和智能体消息新增表格与标题格式支持

博客介绍 Google Chat 中的应用和智能体可通过 Google Chat API 使用标准 Markdown 发送包含表格和标题的消息。标题支持三级（#、##、###），表格与标题内的文本可用粗体、斜体、链接和 emoji；网页端可直接在消息中查看并可滚动查看较宽表格，Android 和 iOS 需点击“Show table”查看完整表格。

**阅读价值：**开发者可了解如何在 Chat 应用消息中加入表格（用于对比选项、状态跟踪、数据展示）和标题（分段长消息如摘要、报告），并找到格式化消息的 API 文档入口。

**证据与限制：**表格和标题无法在 Chat 消息输入框中手动创建，仅限应用和智能体发送；移动端在消息内直接查看表格的支持尚未上线，当时需点击“Show table”。

[原文](https://workspaceupdates.googleblog.com/2026/11/make-messages-in-google-chat-from-apps-and-agents-easier-to-read-with-tables-and-headings.html)
