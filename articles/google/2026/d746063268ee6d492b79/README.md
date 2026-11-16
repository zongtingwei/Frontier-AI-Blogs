# Interactions API 正式成为 Gemini 模型与智能体主要接口

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-22

博客宣布 Interactions API 正式可用，采用稳定 schema，成为当时 Gemini 模型与智能体的主要接口；其公开测试始于 2025 年 12 月。统一调用支持模型推理、Managed Agents 和后台长任务，并更新工具混用、Deep Research、媒体生成及 typed steps；Flex 层官方称可降本 50%，付费层保留历史交互 55 天。文档默认采用新接口，并提供迁移指南和旧代码切换。

### 用途

新项目可通过 Python、JavaScript SDK 或 LiteLLM、Eigent、Agno 接入，用较少代码统一处理推理、智能体与长任务，并按字段迁移旧应用。

### 证据与限制

Gemini Omni 当时标为即将推出，不能视为已交付。generateContent 仍获完整支持并继续接收主线模型，但长时模型和智能体的前沿能力预计逐步仅登陆新接口；成本降幅为官方口径。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/interactions-api-general-availability)
