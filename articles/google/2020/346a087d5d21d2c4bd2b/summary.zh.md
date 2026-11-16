---
article_id: 346a087d5d21d2c4bd2b
source_content_hash: 53c99267d5be3f14fa919b71f595d56c9f2c5ea59041fa7e4f77b6be12c9d108
generated_at: '2026-11-16T12:41:15+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 53c99267d5be3f14fa91
source_anchor: Add service accounts from primary and secondary domains without turning
  the “Allow external members in the group” setting on
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:15+00:00'
  source_content_hash: 53c99267d5be3f14fa919b71f595d56c9f2c5ea59041fa7e4f77b6be12c9d108
  reading_scope: full_text
---

# Google Groups 测试版支持服务账号

博客介绍 Groups 在测试版中全面支持服务账号：可添加来自主域名和辅助域名的服务账号而无需开启“允许外部成员”设置，管理控制台的 Groups 页面和审计日志中显示服务账号成员类型，并可通过管理控制台和 Cloud Identity Groups API 添加、移除和管理服务账号成员。该功能基于此前 Cloud Identity Groups API 测试版及无需全域委派的用法发布，不影响 Admin SDK Group APIs。

**阅读价值：**管理员和开发者可借此通过服务账号自动化用户管理、迁移和与其他应用的集成，无需域级委派即可用 Groups API。

**证据与限制：**处于测试阶段，面向管理员和开发者，对终端用户无影响；官方注明不影响 Admin SDK Group APIs。

[原文](https://workspaceupdates.googleblog.com/2020/08/service-accounts-in-google-groups-beta.html)
