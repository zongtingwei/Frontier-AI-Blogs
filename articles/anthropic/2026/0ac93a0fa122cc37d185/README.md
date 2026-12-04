# Claude Managed Agents 记忆功能公开测试

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-23

博客介绍，Claude Managed Agents 的记忆功能当时已进入公开测试，使智能体能把一次会话中学到的内容带入下一次会话，而非每次从零开始。记忆挂载到文件系统，由 Claude 使用现有的 bash 和代码执行工具读写；记忆以文件保存，因此可导出、通过 API 管理，并决定智能体保留哪些内容。

### 用途

帮助当时使用 Managed Agents 的开发者理解跨会话记忆的实现方式，以及如何通过文件和 API 导出、管理和控制智能体保留的内容。

### 证据与限制

原文仅为公开测试功能简介，未提供记忆效果评测、存储限制、隐私安全细节或正式可用时间。

[原文](https://claude.com/changelog/managed-agents-memory-beta)
