---
article_id: f94212a91d87ace06d83
source_content_hash: 7d294eaf08d9ea417bde8e72b2a511ad931c81326931c4dc147e9726859ac4be
generated_at: '2026-11-16T12:46:46+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 7d294eaf08d9ea417bde
source_anchor: The Tables feed allows tables to be placed anywhere on the sheet
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:46:45+00:00'
  source_content_hash: 7d294eaf08d9ea417bde8e72b2a511ad931c81326931c4dc147e9726859ac4be
  reading_scope: full_text
---

# Google Docs 新增两个电子表格 Data API

博客介绍 2009 年 6 月 Google Spreadsheets 上线两个新的 Data API：Tables feed 支持表格放置在工作表任意位置、每个工作表可含多个表格并为每列提供基于列的元数据；Records feed 提供表格内行的记录 feed，记录具有稳定 ID（移动行时行 ID 保持不变）。适用于 Standard、Premier、Education、Team 和 Partner 版本，仅 US English。

**阅读价值：**帮助开发者了解当时两个 API 的能力差异，并可通过官方链接开始使用 Tables 和 Records Feeds。

**证据与限制：**仅 US English；博客未提供 API 用法示例或性能限制细节。

[原文](https://workspaceupdates.googleblog.com/2009/06/two-new-spreadsheet-apis-in-google-docs.html)
