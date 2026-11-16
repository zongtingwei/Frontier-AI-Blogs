---
article_id: ef0089abd91638a43c7e
source_content_hash: d764c3f3f3fd0a13ac32656f07fd1d49945e7dc7576a51d2f18587c5b1e24519
generated_at: '2026-11-16T12:54:01+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: d764c3f3f3fd0a13ac32
source_anchor: Starting today, it will not be possible to download historical data
  or access it outside of Sheets
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:54:00+00:00'
  source_content_hash: d764c3f3f3fd0a13ac32656f07fd1d49945e7dc7576a51d2f18587c5b1e24519
  reading_scope: full_text
---

# Google Sheets 限制 GOOGLEFINANCE 历史数据的外部访问

博客宣布 GOOGLEFINANCE 的历史证券数据将不能再通过下载、Apps Script 或 API 在 Sheets 外部访问。已有由该函数生成历史数据的表格，在尝试下载或通过脚本、API 访问时，相应单元格会显示“#N/A”。用户仍可在 Sheets 应用内查看历史数据，并继续下载或以脚本、API 访问当前数据。

**阅读价值：**使用 GOOGLEFINANCE 的自动化流程或数据导出任务需要据此检查兼容性，并区分历史数据与当前数据的访问方式。

**证据与限制：**这是当时的产品变更说明，不涉及历史数据内容是否准确，也没有说明替代接口或迁移方案。

[原文](https://workspaceupdates.googleblog.com/2016/09/historical-googlefinance-data-no-longer.html)
