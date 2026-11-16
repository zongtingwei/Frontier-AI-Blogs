---
article_id: f93f5aa53db124eab571
source_content_hash: 1c7ea41c6f7e2b2db59b30eae1428e22dd066ccbc84ebacc842ff6068ace904c
generated_at: '2026-11-16T12:42:09+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 1c7ea41c6f7e2b2db59b
source_anchor: officially shut down on January 19, 2021
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:07+00:00'
  source_content_hash: 1c7ea41c6f7e2b2db59b30eae1428e22dd066ccbc84ebacc842ff6068ace904c
  reading_scope: full_text
---

# Google App Maker 将于2021年1月19日关停

博客宣布因使用率低，Google App Maker 将在2020年逐步停用，并于2021年1月19日正式关停。2020年4月15日起不能再创建新应用，2021年1月19日起现有应用停止工作且无法访问；Cloud SQL 中存储的数据保留并继续遵循 GCP 账户政策。官方建议按用途改用 AppSheet（业务流程自动化）、App Engine（应用开发）或 Google Forms（数据收集），应用代码无法直接迁移。

**阅读价值：**管理员和开发者可据此安排应用审查、导出与删除（导出应用、删除应用、删除关联 Cloud 项目），并参考官方提供的替代方案规划迁移。

**证据与限制：**应用数据（存储在 Cloud SQL）按 GCP 账户政策保留，App Maker 应用本身的数据可在编辑器中导出至2021年1月19日；管理员会收到含应用清单和用量统计的 CSV 文件；替代方案为当时官方建议，非自动迁移路径。

[原文](https://workspaceupdates.googleblog.com/2020/01/app-maker-update.html)
