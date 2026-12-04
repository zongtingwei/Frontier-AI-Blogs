# MCP 第五版规范支持无状态部署与标准化扩展

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-07-28

Model Context Protocol 第五版规范将双向有状态协议改为请求/响应模型，使服务器可部署在 serverless 和 edge 基础设施上。MCP Apps 与 Tasks 纳入版本化扩展框架，可在不改核心协议的情况下增加交互界面和长时间任务；授权则对齐生产环境 OAuth 2.0 与 OIDC，以便连接 Entra、Okta 等企业身份系统。

### 用途

为 MCP 服务器的无状态部署、扩展功能治理和企业身份集成提供明确的协议设计方向。

### 证据与限制

博客仅表示支持正在 Claude 产品中逐步推出，未给出各产品完成时间、迁移兼容性说明或性能验证结果。

[原文](https://claude.com/changelog/mcp-2026-07-28)
