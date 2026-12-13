# Managed Agents：解耦智能体的大脑与双手

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-08

Anthropic 介绍 Claude Platform 上的 Managed Agents 托管服务，将智能体拆解为 session（事件日志）、harness（调用 Claude 的循环）和 sandbox（执行环境）三个可独立替换的接口。博客称单容器耦合设计存在故障难排查、容器内凭据易受提示注入攻击等问题，解耦后 p50 TTFT 约降 60%、p95 降超 90%，并支持通过 MCP 代理和 Git 仓库令牌使沙盒内代码不接触凭据。

### 用途

了解长时程智能体系统的架构设计思路：如何用稳定接口隔离易变实现、将凭证移出沙盒的安全模式、以及把会话日志作为上下文窗口外可查询对象的上下文管理方法，可参考用于自建智能体基础设施。

### 证据与限制

这是 Anthropic 对其自有服务的官方设计说明，性能数据（TTFT 降幅）为企业自报，未提供实验细节；接口能力和可用性以官方文档为准，可能随产品更新变化。

[原文](https://www.anthropic.com/research/managed-agents)
