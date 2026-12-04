---
article_id: fba6b58be2c4a40a88fb
source_content_hash: dd747b39c3dc0c50fcf4bf2a80c50082bd0180ac754cc8f7963ad4c94c657670
generated_at: '2026-12-04T12:16:10+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: dd747b39c3dc0c50fcf4
source_anchor: Owners on Enterprise plans can now give each group its own
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:09+00:00'
  source_content_hash: dd747b39c3dc0c50fcf4bf2a80c50082bd0180ac754cc8f7963ad4c94c657670
  reading_scope: full_text
---

# Claude Code 支持按组配置托管设置

博客介绍，Enterprise 的 Owner 当时可为各组分别设置 Claude Code 服务端托管配置，不再只能使用全组织统一配置；组可经身份提供商的 SCIM 导入，或在管理控制台创建。管理员需给组排序，成员完整采用其最高优先级组的配置且不合并；未入组成员采用已设置的 Everyone else 配置，否则没有服务端托管设置。Owner 或 Primary Owner 可切换及切回该模式，切换前可用 Check effective settings 查看成员将获得的设置。

**阅读价值：**便于按团队实施差异化模型与工具策略，并在正式切换前核对每位成员实际生效的完整配置。

**证据与限制：**该功能当时已普遍可用，但启用 HIPAA 的组织除外；组的模型限制只适用于本地会话。未主动切换前配置不变，博客未说明不同策略的实际管理效果。

[原文](https://claude.com/changelog/claude-code-settings-by-group)
