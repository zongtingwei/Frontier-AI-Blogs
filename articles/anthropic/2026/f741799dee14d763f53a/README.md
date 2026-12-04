# Claude apps gateway 提供自托管 Claude Code 云部署控制面

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-29

博客介绍，Claude apps gateway 当时作为自托管控制面，用于在 Amazon Bedrock、Google Cloud 或 Microsoft Foundry 上运行 Claude Code，提供企业 SSO 登录、集中执行策略、基于角色的访问和按用户成本归因。它替代逐开发者云凭证、向每台笔记本推送设置及独立费用工具；网关以 Linux 上单个无状态容器运行并依赖 PostgreSQL，开发者入职和离职分别通过在身份提供商中添加或移除用户完成。

### 用途

可用于集中管理多云 Claude Code 部署的身份、权限、策略和成本归属，并简化开发者加入与退出流程。

### 证据与限制

需要自行托管 Linux 容器和 PostgreSQL，博客仅列出三种云平台；未提供安全、可靠性或成本节省的独立验证。

[原文](https://claude.com/changelog/claude-apps-gateway)
