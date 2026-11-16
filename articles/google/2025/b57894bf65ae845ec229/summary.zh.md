---
article_id: b57894bf65ae845ec229
source_content_hash: c711c6a8f8174027cdf5395292d7c8dc87a6733b45bd2bc6a6f66c1e9214b0ba
generated_at: '2026-11-16T11:38:41+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: c711c6a8f8174027cdf5
source_anchor: CloudM also migrates the data while maintaining historical timestamps
  to ensure users can continue conversations
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:41+00:00'
  source_content_hash: c711c6a8f8174027cdf5395292d7c8dc87a6733b45bd2bc6a6f66c1e9214b0ba
  reading_scope: full_text
---

# 通过 CloudM 将 Microsoft Teams 频道迁移到 Google Chat 空间

博客介绍 Workspace 合作伙伴 CloudM 的迁移方案，可将 Microsoft Teams 频道中的协作数据导入 Google Chat 空间。迁移范围包括公开和私有频道消息、公开频道附件、表情回应，以及映射到对应空间的频道成员；迁移还保留历史时间戳，以便团队接续原有讨论。

**阅读价值：**可用于平台切换时迁移频道讨论与知识资料，并以保留时间戳和成员映射作为迁移验收检查项。

**证据与限制：**当时面向所有 Google Workspace 客户，但必须另购 CloudM 许可证。原文仅明确支持公开频道附件，未说明私有频道附件或其他 Teams 数据类型，也未提供迁移完整率、耗时或实测结果。

[原文](https://workspaceupdates.googleblog.com/2025/02/migrate-data-from-microsoft-teams-to-google-chat.html)
