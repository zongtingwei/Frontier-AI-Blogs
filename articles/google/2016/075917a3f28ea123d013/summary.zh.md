---
article_id: 075917a3f28ea123d013
source_content_hash: db540da2fe1fb327d4406850336359466c126a86f9389eadd875f6051014567b
generated_at: '2026-11-16T12:44:16+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: db540da2fe1fb327d440
source_anchor: split delimited data (e.g. data separated by commas) from one column
  across multiple columns
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:15+00:00'
  source_content_hash: db540da2fe1fb327d4406850336359466c126a86f9389eadd875f6051014567b
  reading_scope: full_text
---

# Google Sheets 新增文本分列功能

博客介绍当时 Google Sheets 推出拆分分隔数据功能，可将一列中以逗号等分隔符分隔的数据拆分到多列。操作方式包括选择列后点击 Data > Split text to columns，可用逗号、分号、句点、空格及自定义分隔符；粘贴数据后也会出现上下文菜单供选择分隔符。

**阅读价值：**需要把粘贴进表格的 CSV 类数据按列拆开的用户，可掌握这两种拆分操作路径。

**证据与限制：**2016年3月的历史功能公告，面向所有最终用户；Scheduled release 晚两周发布。

[原文](https://workspaceupdates.googleblog.com/2016/03/easily-convert-text-to-columns-in.html)
