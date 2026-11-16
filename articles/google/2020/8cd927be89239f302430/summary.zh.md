---
article_id: 8cd927be89239f302430
source_content_hash: 26100fe842daedfac6aeb8b03fce9928f169326f85af8131a90c9d7d0434b54b
generated_at: '2026-11-16T12:48:36+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 26100fe842daedfac6ae
source_anchor: There has been an additional delay to the turndown of the Sheets v3
  API
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:48:36+00:00'
  source_content_hash: 26100fe842daedfac6aeb8b03fce9928f169326f85af8131a90c9d7d0434b54b
  reading_scope: full_text
---

# Sheets API v3停用时间再次延后并要求迁移到v4

博客更新了 Sheets API v3 的停用时间：后续公告将全部组件停用日期延至2021年8月2日；此前还曾延至2021年6月8日、2021年1月26日和2020年9月30日。最初计划要求开发者将应用迁移到 Sheets API v4，并规定2020年4月9日起部分 v3 作用域不能再用于列出用户表格。

**阅读价值：**开发者可据此调整迁移计划、检查 v3 作用域依赖，并按照迁移指南改造仍使用 v3 的应用。

**证据与限制：**这是包含多次历史延期的官方时间线；最终日期和停用范围以博客最后列出的更新为准。博客没有说明每个 v3 组件的替代接口细节，也未证明迁移后的应用行为完全等价。

[原文](https://workspaceupdates.googleblog.com/2020/02/sheets-api-migration-update.html)
