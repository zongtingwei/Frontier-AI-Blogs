---
article_id: 9dd1ff43232ba2181f98
source_content_hash: 1e103c5bda1a1e7bead9b76b93ad314e1cdb567753c08efa95f68791311b13d7
generated_at: '2026-11-13T08:21:16+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 6a16e073e9ebe9
source_anchor: The gateway is run as a single stateless container deployed on Linux
  and backed by a PostgreSQL database.
validation: schema, Chinese text, exact source anchor, source version
---

# 面向 Amazon Bedrock 和 Google Cloud 的 Claude 应用网关

文章介绍当时推出的 Claude apps gateway，旨在统一管理企业经云平台使用 Claude Code 时的登录、策略、权限和个人成本归属。网关以 Linux 上的无状态容器运行，配合 PostgreSQL，集中保管上游凭据并对接企业身份提供商，支持策略执行、用量遥测、分层支出上限和跨提供商路由。官方称，除非配置使用 Claude API，网关不会向 Anthropic 发送推理流量或用量数据。

**阅读价值：**适合企业平台团队评估 Claude Code 的统一身份接入、费用治理、凭据管理及多云推理部署方式。

**证据与限制：**这是当时的产品架构与功能介绍，未提供性能、可靠性或安全审计结果；部署和遥测收集需要企业自行运营。

[原文](https://claude.com/resources/articles/introducing-the-claude-apps-gateway)
