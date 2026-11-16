# BigQuery 中的 Workspace 审计日志导出新增 Drive 标签元数据

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-03-27

博客介绍在 BigQuery 中分析 Workspace 审计日志的管理员，现在导出的 Google Drive 审计事件会附带 Drive 标签元数据。管理员可使用 Drive 标签为 Drive 项目（包括 Docs、Sheets、Slides 中的内容以及上传的 PDF、Word 等文件）附加文件敏感度等描述性元数据，并可通过按标签条件筛选，将分析聚焦于重要文件的相关活动。该功能当时已可用，仅限 Enterprise Essentials Plus、Enterprise Standard/Plus、Education Standard/Plus 版本。

### 用途

管理员可了解如何在 BigQuery 中利用 Drive 标签元数据筛选审计日志，按文件敏感度等维度聚焦高价值文件的共享、下载等活动分析，并可查阅设置日志导出的帮助文档。

### 证据与限制

仅面向管理员，最终用户无相关设置；仅限特定企业版和教育版客户；博客未说明元数据覆盖的完整事件类型列表，需参考帮助中心。

[原文](https://workspaceupdates.googleblog.com/2024/03/workspace-audit-log-exports-in-bigquery-drive-label-metadata.html)
