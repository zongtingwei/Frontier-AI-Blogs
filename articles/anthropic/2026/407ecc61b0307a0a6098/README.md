# Workload Authorization Grant（WAG）：面向代理安全访问的开放标准介绍

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-08

博客介绍 Anthropic 参与制定的开放标准 Workload Authorization Grant（WAG），基于 OAuth 为每个代理签发短生命周期、可追溯、权限受控的凭据，替代共享 API 密钥或服务账户。WAG 已提交为 IETF 草案，由 Anthropic、Defakto、Okta、OpenAI、Ping Identity 的工程师共同撰写。博客报告 Claude Tag（公测）与 Claude Managed Agents（私测）已支持，Datadog、PostHog 的 MCP 服务器及 Defakto 已支持，Okta 在开发中，CVS Health 用于连接内部 MCP 服务器。

### 用途

企业安全团队可参考该标准为代理设计可撤销、按代理隔离的访问控制；MCP 服务器与代理平台开发者可依据 IETF 草案和协议扩展文档实现 WAG 支持。

### 证据与限制

内容为官方发布公告，支持状态为当时报告：Claude Tag 为公开 beta，Claude Managed Agents 为私有 beta；企业案例（如 CVS Health）为厂商自述，标准仍处 IETF 草案阶段。

[原文](https://claude.com/resources/articles/workload-authorization-grant)
