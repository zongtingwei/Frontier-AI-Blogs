---
article_id: 348b704d47f92c8dcaa1
source_content_hash: 59ca6e0b43645b949a4cb4ef1e321f9c4cb901586c1bd1a43f3d7b880ced11f8
generated_at: '2026-11-16T11:09:55+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 59ca6e0b43645b949a4c
source_anchor: map separate data series to their own unique x-axis, rather than forcing
  all series in a single chart
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:55+00:00'
  source_content_hash: 59ca6e0b43645b949a4cb4ef1e321f9c4cb901586c1bd1a43f3d7b880ced11f8
  reading_scope: full_text
---

# Google Sheets 支持多 x 轴散点图的创建与导入

博客介绍 Google Sheets 新增支持创建和编辑具有多个独立 x-series 的散点图，可为每个数据系列映射独立的 x 轴，而不必强制所有系列共用同一横轴范围。该功能还改进了与 Microsoft Excel 的导入导出兼容性：此前导入含多 x 轴散点图的 Excel 文件会丢失额外坐标轴并回退为单一 x 轴，现在可在两个平台之间正确保留配置。

**阅读价值：**需要在同一散点图中绘制不同 x 轴数据的用户可直接在 Sheets 中完成，且在 Sheets 与 Excel 之间往返传输电子表格时保留多 x 轴图表设置，减少手工重建。

**证据与限制：**功能无管理员控制；逐步推出于 2026 年 7 月 29 日（Rapid）和 8 月 14 日（Scheduled）开始，最长 15 天可见；面向所有 Google Workspace 客户和个人 Google 账号用户。

[原文](https://workspaceupdates.googleblog.com/2026/07/create-and-import-scatter-charts-with-multiple-x-series-in-Google-Sheets.html)
