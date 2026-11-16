---
article_id: 403d411365c3fe112c67
source_content_hash: 899d7757c4784936f9f9f8dd8087d2c3a0db825bb3ee2ef71359ce7979ab05e2
generated_at: '2026-11-16T11:52:35+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 899d7757c4784936f9f9
source_anchor: admins can now focus their analysis on activity occurring on their
  most important files by filtering on label conditions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:34+00:00'
  source_content_hash: 899d7757c4784936f9f9f8dd8087d2c3a0db825bb3ee2ef71359ce7979ab05e2
  reading_scope: full_text
---

# BigQuery 中的 Workspace 审计日志导出新增 Drive 标签元数据

博客介绍在 BigQuery 中分析 Workspace 审计日志的管理员，现在导出的 Google Drive 审计事件会附带 Drive 标签元数据。管理员可使用 Drive 标签为 Drive 项目（包括 Docs、Sheets、Slides 中的内容以及上传的 PDF、Word 等文件）附加文件敏感度等描述性元数据，并可通过按标签条件筛选，将分析聚焦于重要文件的相关活动。该功能当时已可用，仅限 Enterprise Essentials Plus、Enterprise Standard/Plus、Education Standard/Plus 版本。

**阅读价值：**管理员可了解如何在 BigQuery 中利用 Drive 标签元数据筛选审计日志，按文件敏感度等维度聚焦高价值文件的共享、下载等活动分析，并可查阅设置日志导出的帮助文档。

**证据与限制：**仅面向管理员，最终用户无相关设置；仅限特定企业版和教育版客户；博客未说明元数据覆盖的完整事件类型列表，需参考帮助中心。

[原文](https://workspaceupdates.googleblog.com/2024/03/workspace-audit-log-exports-in-bigquery-drive-label-metadata.html)
