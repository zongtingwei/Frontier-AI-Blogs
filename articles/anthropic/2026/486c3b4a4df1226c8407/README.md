# AWS 上构建 Claude 的新方式：Managed Agents 与 AI Factories

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-02

博客在 re:Invent 上宣布两种新的 AWS 构建方式：Claude Managed Agents for Amazon Bedrock（公开预览）由 AWS 运行服务，支持可连续工作数小时的代理，并可配合 IAM 和 CloudTrail 治理控制；Claude via AWS AI Factories 首次将 Claude Opus、Sonnet、Haiku 模型部署到客户自有数据中心，推理完全在本地运行，提示和输出默认留在本地。博客还介绍了与超过 100 家客户共同开发的 Enterprise Frontier Safeguards（EFS），处于公开测试阶段，支持零数据保留，但不覆盖 Claude Managed Agents 会话。

### 用途

帮助企业在 AWS 上选择合适的 Claude 部署与代理构建方案：需要长期运行复杂任务可用 Managed Agents，有数据主权或合规要求可考虑本地部署的 AI Factories，并评估 EFS 的安全监控与数据保留安排。

### 证据与限制

博客介绍当时的发布信息，Managed Agents 为公开预览，EFS 为公开测试且仅限符合条件的客户；Claude Fable 的可用性因地区而异；EFS 当时未覆盖 Claude Managed Agents 会话，具体可用性需与 AWS 或 Anthropic 确认。

[原文](https://claude.com/resources/articles/new-ways-to-build-with-claude-on-aws)
