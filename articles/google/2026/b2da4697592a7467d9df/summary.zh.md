---
article_id: b2da4697592a7467d9df
source_content_hash: 8c526e90df379599a5145b98305334ec0087c631dbc4a01a573ce8d0acc3d934
generated_at: '2026-11-16T11:08:17+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 8c526e90df379599a514
source_anchor: Sheets calculates the minimum, first quartile, median, third quartile,
  maximum, mean, and outliers
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:08:17+00:00'
  source_content_hash: 8c526e90df379599a5145b98305334ec0087c631dbc4a01a573ce8d0acc3d934
  reading_scope: full_text
---

# Google Sheets 原生支持箱线图

博客宣布 Google Sheets 原生新增箱线图：选中原始数值区间后自动计算最小值、四分位数、中位数、最大值、均值和离群值，无需辅助公式，可选择含/不含式四分位算法并显示或隐藏内部点、离群值、均值标记与均值线。同时改善 Excel 导入兼容性：此前含箱线图的 Excel 文件导入会丢失图表，现在可保留并反向导出为可编辑图表。

**阅读价值：**了解在 Sheets 中直接创建统计分布图的操作，以及 Excel 双向兼容时数据引用与格式的保留情况。

**证据与限制：**博客未说明四分位算法细节外的计算精度问题；功能面向所有 Workspace 客户与个人账号，采用 2026 年 10 月起的渐进式发布。

[原文](https://workspaceupdates.googleblog.com/2026/10/create-box-and-whisker-charts-in-google-sheets.html)
