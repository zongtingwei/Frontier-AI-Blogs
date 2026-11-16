---
article_id: 0d203e770a0544d158c5
source_content_hash: d9c596580e2de6170687f0cca6960b56a9d5243ce0509ddabed77228b03b6810
generated_at: '2026-11-16T11:46:19+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: d9c596580e2de6170687
source_anchor: Sheets will now automatically use regional-specific decimal separators
  based on your spreadsheet's locale
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:46:19+00:00'
  source_content_hash: d9c596580e2de6170687f0cca6960b56a9d5243ce0509ddabed77228b03b6810
  reading_scope: full_text
---

# Google Sheets 支持区域小数格式和分号自动导入

博客介绍两项 Sheets 改进：数字键盘的小数键会根据电子表格区域设置插入对应的小数分隔符，例如法国常用逗号；导入 CSV 时，Sheets 会自动识别分号作为列分隔符。后者解决了小数使用逗号、文本分隔使用分号时需要手动指定分隔符的问题。

**阅读价值：**适合跨地区协作和处理本地化 CSV，可减少手动改分隔符及导入后列错位的工作。

**证据与限制：**区域小数分隔符取决于电子表格 locale；公告未说明对所有历史文件或复杂 CSV 边界情况的处理。功能没有管理员控制。

[原文](https://workspaceupdates.googleblog.com/2023/02/expanding-power-of-google-sheets.html)
