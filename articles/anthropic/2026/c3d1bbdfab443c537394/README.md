# 自托管 Claude Managed Agents：在自己的安全边界内运行智能体

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-12

博客介绍自托管版 Claude Managed Agents，可在私有 beta 中让企业把 agent harness、沙箱、凭据（vaults）和会话历史全部运行在自己的云或本地环境中，并自选模型请求去向（Anthropic、Amazon Bedrock、Google Agent Platform、Microsoft Foundry 或自有网关）。架构设计遵循四项原则：大脑（harness）与手（沙箱）分离、凭据不进入沙箱、可按允许主机列表限制网络访问、每次会话通过 OpenTelemetry 导出完整记录。

### 用途

帮助需要在自有环境运行无人值守 agent（如修复构建、测试发布、分诊告警）的安全和平台团队评估部署方案；开发者可了解与托管版相同的核心 API 及零数据保留（ZDR）、自有密钥管理等合规配置选项。

### 证据与限制

该功能当时处于 private beta，需联系 Anthropic 客户团队申请访问；博客为官方产品介绍，未提供实际部署案例或性能数据。

[原文](https://claude.com/resources/articles/self-hosted-claude-managed-agents)
