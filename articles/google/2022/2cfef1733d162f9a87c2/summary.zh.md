---
article_id: 2cfef1733d162f9a87c2
source_content_hash: 35539ecc51c2de8ed237b8b6230c9a105feb12fa18964139ebd20c64f875552d
generated_at: '2026-11-16T11:47:48+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 35539ecc51c2de8ed237
source_anchor: admins can now download log event data from the security investigation
  tool to as a .CSV file
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:47:47+00:00'
  source_content_hash: 35539ecc51c2de8ed237b8b6230c9a105feb12fa18964139ebd20c64f875552d
  reading_scope: full_text
---

# 安全调查工具支持导出CSV搜索结果

管理员除了导出 Google Sheets 文件外，还可以将安全调查工具中的日志事件数据下载为 CSV，以便在工具外继续分析，CSV 导出上限为 100,000 行。导出的 Sheets 文件共享权限遵循域配置，如果新建文件默认向所有人共享，导出数据也可能对所有人可见。

**阅读价值：**适合将安全日志交给外部分析流程、脚本或审计工具处理，并保留大规模事件数据的离线分析能力。

**证据与限制：**CSV 导出最多 100,000 行；导出的 Sheets 可能继承宽松的域共享设置，管理员需要注意数据暴露范围。

[原文](https://workspaceupdates.googleblog.com/2022/06/csv-exports-for-security-investigation-tool-data.html)
