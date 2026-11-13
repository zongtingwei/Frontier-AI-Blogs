---
article_id: 2e22760a99b9b288b63c
source_content_hash: a7147d1592b7fe3d9862cab4a41fa584bb0a1270ca36fca5c4aa3dd2cc6278f3
generated_at: '2026-11-13T06:57:13+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 969ba134dac8cf
source_anchor: that handles orchestration, context management, and error recovery
  stays on Anthropic’s infrastructure
validation: schema, Chinese text, exact source anchor, source version
---

# Claude Managed Agents 更新：自托管沙箱与 MCP 隧道

文章介绍 Managed Agents 的自托管沙箱：工具在企业自有或选定服务商的环境执行，企业控制计算资源、运行镜像及安全策略，而编排、上下文管理和错误恢复仍由 Anthropic 基础设施承载。MCP 隧道通过企业部署的轻量网关建立出站连接，让智能体访问私有服务，无需公开端点或新增入站规则；当时沙箱为公开测试，隧道为研究预览。

**阅读价值：**帮助企业区分智能体编排与工具执行的部署边界，并评估接入私有数据库、内部 API 及自定义计算环境的方式。

**证据与限制：**自托管沙箱不意味着模型及完整智能体系统都在本地运行；所给正文未详细列出推理请求和工具结果的数据流，也未提供独立安全审计或各服务商性能的统一测试。

[原文](https://claude.com/resources/articles/claude-managed-agents-updates)
