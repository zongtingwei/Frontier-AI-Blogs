# 第三方云组织的 Desktop 默认启用 Unified Claude

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-10

博客介绍，Unified Claude 当时已普遍可用，并在使用 Amazon Bedrock、Google Cloud 或 Microsoft Foundry 的组织的当前 Claude Desktop 版本中默认开启，用户无需先选聊天或 Claude Cowork。支持 Cowork 的设备会按 Cowork 设置启动会话，其他设备启动聊天，历史聊天和任务仍留在侧栏；未设置的 desktopHome 会按 standard 处理，因此原先仅开聊天的用户也会获得 Cowork。

### 用途

管理员可通过 Enterprise Admin Console 的 Unified Claude 开关，或经 MDM、bootstrap server 设置 desktopHome；设为 off 会关闭聊天和 Cowork 但保留 Claude Code。若设置 chatSessionRetentionDays，也应同时设置 coworkSessionRetentionDays。

### 证据与限制

默认行为仅针对使用上述第三方云的组织及当前 Desktop 版本；设备是否支持 Cowork 会决定会话类型，配置变更也可能扩大用户可用功能。

[原文](https://claude.com/changelog/unified-claude-desktop-on-by-default)
