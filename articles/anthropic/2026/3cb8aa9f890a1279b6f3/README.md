# Claude Desktop 第三方部署支持自动删除空闲会话

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-10

博客介绍 Claude Desktop 第三方（3P）部署新增会话保留功能：管理员可设置 chatSessionRetentionDays、coworkSessionRetentionDays 或 codeSessionRetentionDays，指定空闲的聊天、Cowork 和 Code 会话在若干天后从用户设备上连同相关文件永久删除。未设置的会话类型不启用自动删除。

### 用途

管理员可据此为第三方部署的 Claude Desktop 配置本地会话数据的保留期限，减少设备上残留的会话记录和文件，满足数据清理或合规需求。

### 证据与限制

该功能仅适用于通过组织自行配置推理提供商的第三方部署版本，不覆盖其他 Claude Desktop 使用方式；具体行为细节需参考官方文档。

[原文](https://claude.com/changelog/desktop-3p-session-retention)
