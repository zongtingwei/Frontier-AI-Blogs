---
article_id: cd0f6baf5bc268ec393d
source_content_hash: 9b3527e23968301518c7d5366c395f829360d426e7c5afe88d88c7bc7fc2157e
generated_at: '2026-11-16T11:10:13+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 9b3527e23968301518c7
source_anchor: importing external files that contained combo charts with a secondary
  axis would result
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:10:13+00:00'
  source_content_hash: 9b3527e23968301518c7d5366c395f829360d426e7c5afe88d88c7bc7fc2157e
  reading_scope: full_text
---

# Google Sheets 新增组合图表创建与导入支持

博客介绍 Google Sheets 上线组合图表功能，支持“组合”图表类型，包括簇状柱形图-折线图、带次坐标轴的簇状柱形图-折线图及自定义组合，可在不同量度和指标下可视化多序列数据而无需手动重绘。同时改进 Excel 导入兼容性：此前导入含次坐标轴组合图表的文件会丢失次坐标轴，此次更新可在导入时保留次坐标轴配置和图表类型。

**阅读价值：**帮助需要在同一图表中展示不同量度数据的用户直接创建组合图表，并确保从 Excel 导入此类文件时不丢失图表配置。

**证据与限制：**功能向所有 Google Workspace 客户及个人 Google 账户用户开放；Rapid Release 域自2026年7月20日、Scheduled Release 域自8月4日起分批推出（最长15天）；无管理员控制项。

[原文](https://workspaceupdates.googleblog.com/2026/07/import-and-create-combo-charts-in-Google-Sheets.html)
