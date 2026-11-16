---
article_id: 716723dc3d0994709f4c
source_content_hash: 28a20c46eb0463b954a1158dd987e436618c11c687f053a7a6f0a23592b720d0
generated_at: '2026-11-16T11:08:26+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 28a20c46eb0463b954a1
source_anchor: Gemini queries run against the full dataset in BigQuery, not just what’s
  visible
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:08:26+00:00'
  source_content_hash: 28a20c46eb0463b954a1158dd987e436618c11c687f053a7a6f0a23592b720d0
  reading_scope: full_text
---

# Google Sheets 中的 Gemini 支持用自然语言分析 BigQuery 数据

博客介绍在 Google Sheets 中通过 Connected Sheets 连接 BigQuery 后，可用 Gemini 以对话方式查询和分析数据。查询针对 BigQuery 中的完整数据集而非表格中可见部分，支持自然语言提问、追问对比，以及描述需求后由 Gemini 生成包含公式、数据透视表和图表的新工作表标签页。2026年10月19日起逐步推出，对管理员默认开启。

**阅读价值：**业务用户可在不离开 Sheets 的情况下完成从查询到仪表盘的端到端分析；数据团队可减少来自业务方的一次性报表和数据提取请求。

**证据与限制：**仅适用于已连接 BigQuery 且有查询权限的用户；功能按博客所述在特定 Workspace 版本和 Google AI 订阅中提供，分阶段推出可见性最长15天。

[原文](https://workspaceupdates.googleblog.com/2026/10/analyze-bigquery-data-using-natural-language-with-Gemini-in-Google-Sheets.html)
