---
article_id: c3d1bbdfab443c537394
source_content_hash: ef7a2c7aa6ca4184714e15651d6f791082056cdbafbb1492aa1d93d05cd2df36
generated_at: '2026-11-13T06:11:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2cd452fd327a74
source_anchor: You operate the Managed Agents server, its database, and the workers
  where agents run
validation: schema, Chinese text, exact source anchor, source version
---

# 在自身安全边界内部署 Claude Managed Agents

文章介绍当时进入私有测试的自托管 Claude Managed Agents，允许企业在自有云或本地运行智能体控制服务、沙箱、凭据管理与会话数据库，并选择模型请求的发送渠道。其安全设计包括执行框架与沙箱分离、在沙箱外注入凭据、限制可访问主机，以及通过 OpenTelemetry 导出完整会话记录；开发者仍使用与托管服务相同的核心 API。

**阅读价值：**帮助企业评估自托管智能体平台的部署责任与数据边界，明确哪些组件自行运营、哪些模型请求仍需发送至所选服务。

**证据与限制：**当时仅为私有测试；自托管不意味着模型推理完全在本地进行。ZDR 仅在组织已有相应安排时适用于发往 Claude 的请求，文章未提供独立安全验证。

[原文](https://claude.com/resources/articles/self-hosted-claude-managed-agents)
