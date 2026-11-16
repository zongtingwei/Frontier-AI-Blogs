---
article_id: 3e81f90cbcb217746f3c
source_content_hash: 5432981fd5b0751c0564838d747a1e7aff55f59248541cc937140ef4520bbc11
generated_at: '2026-11-16T13:00:59+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 5432981fd5b0751c0564
source_anchor: getHistoricalStockInfo which returns the historical information for
  that stock
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:00:58+00:00'
  source_content_hash: 5432981fd5b0751c0564838d747a1e7aff55f59248541cc937140ef4520bbc11
  reading_scope: full_text
---

# Google Apps Script Finance Service 新增股票现价与历史数据函数

博客介绍 Google Apps Script 的新 Finance Service，提供两个函数：getStockInfo 返回指定股票代码的当前市场信息，getHistoricalStockInfo 返回指定日期范围内的历史信息。博客提供了相关函数使用说明入口。

**阅读价值：**适合在 Google Apps Script 中按股票代码读取当前或历史市场信息，用于表格自动化和基础数据处理。

**证据与限制：**功能面向 Premier 和 Education Editions，语言为 Google Docs 支持的全部语言。博客未说明数据来源、覆盖市场、更新延迟、字段定义、准确性或函数当前是否仍可用。

[原文](https://workspaceupdates.googleblog.com/2009/09/google-finance-for-google-apps-script.html)
