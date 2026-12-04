---
article_id: 9fff9d54c46d6e0273bf
source_content_hash: 29398d73ab25609a764f1d902ab71c05069669411728fa7400ca45fd3fa665c2
generated_at: '2026-12-04T12:16:10+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 29398d73ab25609a764f
source_anchor: Unified Claude is now generally available and on by default in current
  versions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:10+00:00'
  source_content_hash: 29398d73ab25609a764f1d902ab71c05069669411728fa7400ca45fd3fa665c2
  reading_scope: full_text
---

# 第三方云组织的 Desktop 默认启用 Unified Claude

博客介绍，Unified Claude 当时已普遍可用，并在使用 Amazon Bedrock、Google Cloud 或 Microsoft Foundry 的组织的当前 Claude Desktop 版本中默认开启，用户无需先选聊天或 Claude Cowork。支持 Cowork 的设备会按 Cowork 设置启动会话，其他设备启动聊天，历史聊天和任务仍留在侧栏；未设置的 desktopHome 会按 standard 处理，因此原先仅开聊天的用户也会获得 Cowork。

**阅读价值：**管理员可通过 Enterprise Admin Console 的 Unified Claude 开关，或经 MDM、bootstrap server 设置 desktopHome；设为 off 会关闭聊天和 Cowork 但保留 Claude Code。若设置 chatSessionRetentionDays，也应同时设置 coworkSessionRetentionDays。

**证据与限制：**默认行为仅针对使用上述第三方云的组织及当前 Desktop 版本；设备是否支持 Cowork 会决定会话类型，配置变更也可能扩大用户可用功能。

[原文](https://claude.com/changelog/unified-claude-desktop-on-by-default)
