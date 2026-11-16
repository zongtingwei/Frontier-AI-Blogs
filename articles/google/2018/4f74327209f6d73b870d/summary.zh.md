---
article_id: 4f74327209f6d73b870d
source_content_hash: ca1aa61d55a4b2538d3de45dbb030287dd4d6e728c29433452c244d2c0e2c482
generated_at: '2026-11-16T12:42:56+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: ca1aa61d55a4b2538d3d
source_anchor: export the raw data for your selected rooms and timeframe from the
  dashboard as a CSV file
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:55+00:00'
  source_content_hash: ca1aa61d55a4b2538d3de45dbb030287dd4d6e728c29433452c244d2c0e2c482
  reading_scope: full_text
---

# Admin 控制台会议室洞察数据支持导出 CSV 文件

博客介绍继 8 月发布 Admin 控制台会议室洞察（room insights）仪表板后，G Suite 新增将所选会议室和时间段的原始数据导出为 CSV 文件的选项。导出文件包含建筑、楼层、资源名称、容量、总预订小时数、平均预订率、平均占用率及预订分布区间（如每天预订超过 8 小时的“Overbooked (8+hrs)”）。

**阅读价值：**管理员可将会议室使用数据导出为 CSV，在仪表板之外做进一步分析，用于评估组织内会议资源的实际使用情况。

**证据与限制：**功能面向所有 G Suite 版本的仅管理员用户，完整上线需 1–3 天；博客未说明 CSV 数据的更新频率或保留期限。

[原文](https://workspaceupdates.googleblog.com/2018/10/export-csv-file-of-room-insights-data.html)
