---
article_id: 445922333f5c9e6140a6
source_content_hash: 5638dbc98766d07df659db4f0bab526f689c665ddbd0fb317426a3e8a8b147b7
generated_at: '2026-12-04T12:17:24+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 5638dbc98766d07df659
source_anchor: Admins on Enterprise plans can now control which models their
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:23+00:00'
  source_content_hash: 5638dbc98766d07df659db4f0bab526f689c665ddbd0fb317426a3e8a8b147b7
  reading_scope: full_text
---

# 企业管理员可按角色控制模型访问与默认模型

博客介绍，Enterprise 计划管理员当时可在管理设置的模型设置页中，按特定角色或整个组织控制用户可访问的模型及可用的 effort levels，模型权限功能处于测试阶段。管理员还能统一设置 chat、Cowork 和 Claude Code 新对话的起始模型，避免常规工作默认使用最昂贵选项；在 Claude Code 中，未自行选模型的用户会在 /model 中看到 Org default 或 Role default。

**阅读价值：**便于企业按岗位限制模型和推理强度，并通过统一默认模型管理新对话的成本与使用策略。

**证据与限制：**仅适用于 Enterprise 计划，模型权限为 beta；博客未提供实际节省金额，也未说明这些控制对其他客户端行为的覆盖范围。

[原文](https://claude.com/changelog/model-entitlements-and-defaults)
