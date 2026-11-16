---
article_id: 2f22f25ba9e7c14ab742
source_content_hash: 61c03b28f57f5582fe16584ceca993ab396d91564c2c90eb3fd64279a806cdc1
generated_at: '2026-11-16T12:54:46+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 61c03b28f57f5582fe16
source_anchor: This launch introduces the option to include hidden and/or filtered
  data in Sheets charts
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:54:45+00:00'
  source_content_hash: 61c03b28f57f5582fe16584ceca993ab396d91564c2c90eb3fd64279a806cdc1
  reading_scope: full_text
---

# Google Sheets 图表可包含隐藏和筛选数据

Google Sheets 网页版图表新增包含隐藏数据和筛选数据的选项。当源数据被隐藏或筛选时，图表会提示数据已移除，并提供纳入选项；网页端设置也会在移动端生效。用户可通过 Chart Editor 的 Include hidden / filtered data 复选框重新排除这些数据，该功能还可避免导入含隐藏数据的 Excel 表格时显示不准确。

**阅读价值：**适合需要控制图表是否反映完整数据集的分析工作，也能减少导入含隐藏数据的 Excel 文件时的图表误读。

**证据与限制：**选项入口只在网页端出现；博客说明 Scheduled release 的发布时间曾从8月3日调整到8月17日，未说明更晚版本行为。

[原文](https://workspaceupdates.googleblog.com/2015/08/include-hidden-and-filtered-data-in.html)
