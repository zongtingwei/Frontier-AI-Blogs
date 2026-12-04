# Claude Code 支持自托管运行环境

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-06

博客介绍，self-hosted environments 可让 Claude Code 会话运行在用户自有基础设施中，设置入口位于管理员设置。会话仍从网页、移动端、桌面端或 routine 启动，但实际运行在用户网络内，靠近内部服务、工具链和安全控制。官方当时仍建议多数企业使用免运维的托管服务；自托管适合有网络、工具或合规要求且能承担部署维护的团队。该功能在 Team 和 Enterprise 上公开测试，默认关闭，且不向采用 zero data retention 的组织提供。

### 用途

帮助需要在自有网络内连接内部系统并满足合规要求的团队评估部署方式，同时明确自托管所需的运维责任。

### 证据与限制

公开测试不等于普遍可用，原文未提供支持的基础设施、成本、性能或服务保障；zero data retention 组织当时不能使用，多数企业仍被建议采用托管方案。

[原文](https://claude.com/changelog/claude-code-self-hosted-environments)
