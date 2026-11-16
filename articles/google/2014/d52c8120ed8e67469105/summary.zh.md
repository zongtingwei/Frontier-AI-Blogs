---
article_id: d52c8120ed8e67469105
source_content_hash: b794ea960d553eddae8eef81a6efcd5450b0f3f87e9e50068f5e936d47eb7bf6
generated_at: '2026-11-16T12:44:46+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: b794ea960d553eddae8e
source_anchor: logging admin actions related to Google Apps Marketplace (GAM) apps
  in Admin console
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:45+00:00'
  source_content_hash: b794ea960d553eddae8eef81a6efcd5450b0f3f87e9e50068f5e936d47eb7bf6
  reading_scope: full_text
---

# Google Apps Marketplace 应用新增管理员操作审计日志

博客介绍当时在管理控制台的 Reporting 部分新增针对 Google Apps Marketplace（GAM）应用的管理员操作日志。管理员可查看安装/卸载 GAM 应用以及授予/撤销应用数据授权的记录。该功能同时适用于 Rapid release 和 Scheduled release 两个发布轨道。

**阅读价值：**帮助域管理员在管理控制台中追溯 GAM 应用的安装、卸载和数据授权操作记录，便于审计与排查。

**证据与限制：**原文仅说明日志覆盖安装/卸载与数据授权两类操作，未提及其他审计事件；发布于2014年6月，描述的是当时的功能状态。

[原文](https://workspaceupdates.googleblog.com/2014/06/additional-audit-logging-for.html)
