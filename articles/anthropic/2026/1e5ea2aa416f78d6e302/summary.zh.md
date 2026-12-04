---
article_id: 1e5ea2aa416f78d6e302
source_content_hash: 370527b4f7b356f91255b33afb34646e294e7e68daee692cee9ee6312111893d
generated_at: '2026-12-04T12:16:31+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 370527b4f7b356f91255
source_anchor: Owners skip custom roles, so until now it was one or the other.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:31+00:00'
  source_content_hash: 370527b4f7b356f91255b33afb34646e294e7e68daee692cee9ee6312111893d
  reading_scope: full_text
---

# 自定义角色可获得 Owner 管理权限

博客介绍，当时可在 Organization settings 的角色 Permissions 页启用 Owner access，使 Custom 角色所属组的成员获得完整管理权限，同时仍受该角色对模型、连接器和功能的限制。该功能在 Claude Enterprise 处于 beta，不包含仅 Primary Owner 可执行的操作；应先将 Owner 加入组，再更改其角色。

**阅读价值：**便于企业把完整管理权限授予指定人员，同时保留模型、连接器和功能层面的治理边界。

**证据与限制：**仅限当时的 Enterprise beta，且不覆盖 Primary Owner 专属操作。管理 Identity & Access 的人员也能为自己的角色启用该权限，因此应仅授予可信人员。

[原文](https://claude.com/changelog/custom-roles-owner-access)
