---
article_id: 302475857203064ce5df
source_content_hash: de461a127dc81e298f95832e0e1eb0af425bed69cee2dd42d731cb126ce8f91b
generated_at: '2026-12-10T07:39:41+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: de461a127dc81e298f95
source_anchor: Google Workspace administrators can now access usage metrics for Gemini
  Notebook in the
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-10T07:39:41+00:00'
  source_content_hash: de461a127dc81e298f95832e0e1eb0af425bed69cee2dd42d731cb126ce8f91b
  reading_scope: full_text
---

# Admin console 增加 Gemini Notebook 使用指标

当时 Google Workspace 管理员可在 Admin console 的 Gemini reports 中查看组织级和用户级 Gemini Notebook 使用情况。组织级表按日期、组织单元或群组统计内容摘要或生成的次数及独立用户数；用户级表可对照其他 Workspace 应用查看采用情况并导出表格或原始数据。管理员还可通过 Admin SDK Reports API 的 gemini_in_workspace_apps 或 BigQuery 日志分析五类事件，其中后台主动生成的 notebook guide 不计入活跃使用总量。指标默认提供，无终端用户设置，适用于当时可访问 Gemini reports 的所有 Workspace 客户。

**阅读价值：**管理员可据此定位高采用团队、安排入门培训，并将使用事件接入现有审计或 BigQuery 分析流程。

**证据与限制：**仅适用于能访问 Gemini reports 的客户；后台 notebook guide 不计入活跃使用，指标反映操作次数和采用情况，不能证明内容质量、节省时间或业务成效。

[原文](https://workspaceupdates.googleblog.com/2026/12/view-gemini-notebook-usage-metrics-in-the-Gemini-reports-dashboard-in-the-Admin-console.html)
