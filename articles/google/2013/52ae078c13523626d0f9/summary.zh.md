---
article_id: 52ae078c13523626d0f9
source_content_hash: ec78f758b0848120d8ca51d9b4c16f8297663515673e45c8296c0305fce3f5bf
generated_at: '2026-11-16T12:45:36+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: ec78f758b0848120d8ca
source_anchor: These logs are available in the control panel under the Reports tab.
  Logging is disabled by default
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:45:36+00:00'
  source_content_hash: ec78f758b0848120d8ca51d9b4c16f8297663515673e45c8296c0305fce3f5bf
  reading_scope: full_text
---

# 控制面板新增 Google Docs 审计日志

博客介绍 Docs 审计日志功能，管理员可在控制面板 Reports 标签下查看用户何时查看或编辑了文档。日志功能默认关闭，需在 Drive and Docs 设置中手动启用。由 API 所做的更改，以及对公开可访问文档（无需身份验证）的查看或编辑，不会被记录。

**阅读价值：**帮助当时的管理员评估并启用文档访问审计，用于合规或安全场景；同时提示两类不会被记录的情况，便于设定审计范围的预期。

**证据与限制：**存在明确记录盲区：API 更改和公开文档的匿名查看/编辑均不入日志；功能仅限 Google Apps 及其 Business、Government、Education 版本，反映 2013 年当时状态。

[原文](https://workspaceupdates.googleblog.com/2013/01/google-docs-audit-logs-in-control-panel.html)
