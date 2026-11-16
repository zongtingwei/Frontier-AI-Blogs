---
article_id: 28b0c80fe605067371e6
source_content_hash: 736bd7177fa409df9cc6866915aa75dd3170369afe05c3f506289bca5d26f880
generated_at: '2026-11-16T11:47:16+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 736bd7177fa409df9cc6
source_anchor: We’re introducing named functions, a new feature that allows you to
  create high-performance custom functions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:47:15+00:00'
  source_content_hash: 736bd7177fa409df9cc6866915aa75dd3170369afe05c3f506289bca5d26f880
  reading_scope: full_text
---

# Google Sheets新增命名函数与高级数组函数

博客介绍命名函数，允许用户创建支持内置 Sheets 公式结构的可复用自定义函数，并从其他表格文件导入。同期新增 LAMBDA、MAP、REDUCE、BYROW、BYCOL、SCAN、MAKEARRAY、XLOOKUP 和 XMATCH，帮助简化复杂公式并增强数组和查找操作。

**阅读价值：**可将重复公式封装为易读、可跨文件复用的函数，并使用新的数组处理和查找函数构建更灵活的表格模型。

**证据与限制：**命名函数默认只存在于创建它的文件，跨文件使用需手动导入；功能按博客所述面向 Workspace 客户、旧版 G Suite Basic/Business 及个人 Google 账号。

[原文](https://workspaceupdates.googleblog.com/2022/08/named-functions-google-sheets.html)
