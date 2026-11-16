---
article_id: 89eba1eb8afa630d5147
source_content_hash: 58275ad8e15d3d3c1a6cd496e20a727b2392006a615270795d19b4fae7ae660f
generated_at: '2026-11-16T11:43:51+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 58275ad8e15d3d3c1a6c
source_anchor: Pivot tables have been expanded to 50,000 rows (previously 30,000)
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:43:50+00:00'
  source_content_hash: 58275ad8e15d3d3c1a6cd496e20a727b2392006a615270795d19b4fae7ae660f
  reading_scope: full_text
---

# Connected Sheets for BigQuery 提高结果行数上限

Connected Sheets 将 BigQuery 数据透视表结果上限从 30,000 行提高到 50,000 行，数据提取结果上限从 25,000 行提高到 50,000 行。博客还说明，创建透视表、删除提取、剪切复制粘贴、插入行和删除列等操作进行了性能改进。

**阅读价值：**适合在 Google Sheets 中分析 BigQuery 更大规模的查询结果，并通过提取编辑器把行数上限调整到不超过 50,000 行。

**证据与限制：**用户必须已配置 BigQuery、拥有相关表或视图访问权，并具备使用 Connected Sheets、透视表和提取的权限。提取默认上限仍为 25,000 行；博客描述的是 2023 年逐步推出的上限。

[原文](https://workspaceupdates.googleblog.com/2023/09/increased-row-limits-in-connected-sheets.html)
