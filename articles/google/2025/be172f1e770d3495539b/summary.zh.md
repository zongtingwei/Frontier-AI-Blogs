---
article_id: be172f1e770d3495539b
source_content_hash: 67a6944b6f1bdc9b21465796eef1936c601468c6dc9b0e9fb88ce763d0270477
generated_at: '2026-11-16T11:36:39+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 67a6944b6f1bdc9b2146
source_anchor: The new grading periods endpoints allow developers to create, modify,
  and read grading periods in Classroom
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:36:39+00:00'
  source_content_hash: 67a6944b6f1bdc9b21465796eef1936c601468c6dc9b0e9fb88ce763d0270477
  reading_scope: full_text
---

# Google Classroom API 正式支持创建与管理评分周期

博客宣布，Google Classroom API 的评分周期接口从开发者预览转为正式发布，开发者可创建、修改、删除和读取课程评分周期。接口还支持在 CourseWork 资源上引用、设置评分周期，并将相关设置应用于已有作业，便于应用代表管理员和教师管理课程评分安排。

**阅读价值：**可用于将教学应用中的评分周期管理接入 Classroom，并为已有作业应用相应周期设置。

**证据与限制：**当时教育管理者和教师均需 Google Workspace for Education Plus 许可。应用集成涉及 OAuth 2.0 授权，管理员可限制域内用户授权应用访问 Classroom 数据；文章未提供接口性能或教学效果评测。

[原文](https://workspaceupdates.googleblog.com/2025/04/create-and-manage-grading-periods-using-google-classroom-api.html)
