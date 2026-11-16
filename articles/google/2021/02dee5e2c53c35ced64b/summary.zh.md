---
article_id: 02dee5e2c53c35ced64b
source_content_hash: 74db14b2e16bd3510bdd57366d2cf0f6746a9e4f5453eaad33a6b9e84a753346
generated_at: '2026-11-16T11:52:37+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 74db14b2e16bd3510bdd
source_anchor: their memberships are automatically kept up to date with a membership
  query
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:35+00:00'
  source_content_hash: 74db14b2e16bd3510bdd57366d2cf0f6746a9e4f5453eaad33a6b9e84a753346
  reading_scope: full_text
---

# Google 动态群组正式发布：按用户属性自动管理群组成员

博客宣布 Google Workspace 的动态群组正式可用。动态群组与其他 Google 群组功能相同，但成员资格会根据查询自动更新，可基于地址、位置、组织、关系等一个或多个用户属性构建。发布时暂不支持用动态群组管理上下文感知访问等策略，官方表示后续会增加该功能。

**阅读价值：**管理员可据此了解动态群组的创建入口（管理控制台或 Cloud Identity API）、所需权限、可用版本范围及发布时的策略管理限制，用于评估是否在组织中启用自动成员管理。

**证据与限制：**功能仅面向 Enterprise Standard、Enterprise Plus、Education Plus 和 Cloud Identity Premium 等特定版本；发布时不能用动态群组管理 context-aware access 等策略。

[原文](https://workspaceupdates.googleblog.com/2021/02/automatic-membership-management-dynamic-groups-generally-available.html)
