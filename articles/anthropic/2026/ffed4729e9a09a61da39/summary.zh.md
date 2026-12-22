---
article_id: ffed4729e9a09a61da39
source_content_hash: a2a7acd936b8eb3a6e3deb4654245e4a69e4ead53363d7deb66f7a3d1d1476bf
generated_at: '2026-12-22T05:56:52+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a2a7acd936b8eb3a6e3d
source_anchor: read nearly the same enrollment records that people with analytics
  access
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:56:52+00:00'
  source_content_hash: a2a7acd936b8eb3a6e3deb4654245e4a69e4ead53363d7deb66f7a3d1d1476bf
  reading_scope: full_text
---

# Admin API 新增 Claude Academy 报名记录只读接口

博客介绍 Admin API 新增只读端点 `GET /v1/organizations/academy/enrollments`，使组织自有软件可读取与 Claude Academy Org 报告页几乎相同的报名记录。组织主所有者需创建带 `read:academy` 权限的 Admin API key，该 key 不过期且不绑定个人。每条记录显示最后变更时间，可反映学员开始或退出课程的时间。

**阅读价值：**企业管理员可借此将 Academy 报名数据接入自有系统，实现无需人工登录的自动化读取与同步。

**证据与限制：**该功能当时面向 Enterprise 计划正式发布（generally available），权限仅限只读；其他计划可用性未在博客中说明。

[原文](https://claude.com/changelog/academy-enrollments-in-the-admin-api)
