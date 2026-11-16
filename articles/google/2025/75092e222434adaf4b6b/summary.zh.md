---
article_id: 75092e222434adaf4b6b
source_content_hash: c7d875427d3a7d742702a4a4861fb9baa3a2ffad7f5932c2232e1d3f73ff0b9e
generated_at: '2026-11-16T11:35:20+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: c7d875427d3a7d742702
source_anchor: Create, modify, and delete student groups within a course.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:19+00:00'
  source_content_hash: c7d875427d3a7d742702a4a4861fb9baa3a2ffad7f5932c2232e1d3f73ff0b9e
  reading_scope: full_text
---

# Google Classroom API 开放学生分组管理预览

博客介绍，Google Classroom API 新增 Student Groups 端点，允许开发者代表教师和管理员，以程序方式读取和管理课程内的学生分组。具体操作包括创建、修改和删除分组，以及添加或移除组内成员。当时这些端点通过 Google Workspace Developer Preview Program 提供，开发者需加入该计划，再按学生分组管理指南开展集成。

**阅读价值：**可将教师使用的其他工具与 Classroom 学生分组连接起来，通过程序维护分组及成员信息。

**证据与限制：**这是开发者预览功能，并非面向所有账户的普遍开放接口。API 请求仅允许代表持有 Google Workspace for Education Plus 许可的教师和管理员发起；原文未提供实际集成效果评测。

[原文](https://workspaceupdates.googleblog.com/2025/08/create-manage-student-groups-classroom-api.html)
