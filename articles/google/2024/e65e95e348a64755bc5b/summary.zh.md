---
article_id: e65e95e348a64755bc5b
source_content_hash: faba03d294224201c8f74b0e11c7b54a7fb7272d3031709b9c3746886e822397
generated_at: '2026-11-16T11:39:48+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: faba03d294224201c8f7
source_anchor: developers can now manage assignment rubrics via the Classroom API.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:39:48+00:00'
  source_content_hash: faba03d294224201c8f74b0e11c7b54a7fb7272d3031709b9c3746886e822397
  reading_scope: full_text
---

# Google Classroom API 支持创建和管理评分量规

Google Classroom API 新增评分量规管理能力，开发者可以读取和写入作业量规，并查看按量规标准拆分的学生提交分数，而不只是总分。Eligibility API 也同步扩展，用于判断哪些用户可以使用新的量规端点。

**阅读价值：**第三方系统可以代表教师批量创建、复用和管理量规，并提取基于标准的成绩，为更细致的学生表现分析和教学工具集成提供接口。

**证据与限制：**功能面向 Google Workspace Education Plus；博客未说明量规端点的具体配额、错误处理或独立教学效果。实际可用性还取决于用户资格和 Classroom API 集成。

[原文](https://workspaceupdates.googleblog.com/2024/12/create-and-manage-rubrics-using-google-classroom-api.html)
