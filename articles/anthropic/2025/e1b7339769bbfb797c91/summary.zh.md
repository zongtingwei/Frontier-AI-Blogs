---
article_id: e1b7339769bbfb797c91
source_content_hash: 01839275dae713dcb13db652c82312fcb19c0d011eea357a74a3bb306cc9008d
generated_at: '2026-11-13T07:08:25+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 560bf0f90a7f89
source_anchor: A single skill can orchestrate multiple MCP servers, while a single
  MCP server can support
validation: schema, Chinese text, exact source anchor, source version
---

# 通过 Skills 与 MCP 服务器扩展 Claude 能力

文章解释 Skills 与 MCP 的职责分工：MCP 提供外部工具和数据连接，Skills 则编码团队的方法、执行顺序及交付标准。它以可比公司估值和 Notion 会议准备为例，说明如何组合数据检索、多步骤处理、格式化与结果保存。文章建议让服务器保留通用工具使用说明，将跨工具流程和呈现规则交给 Skills，并避免两者指令冲突；同时注明 Agent Skills 当时已作为开放标准发布。

**阅读价值：**帮助团队判断需求属于工具连接还是流程知识，并据此拆分可复用的服务器与技能，减少重复解释工作规范的成本。

**证据与限制：**属于概念说明与工作流示例，没有提供可靠性、效率或合规效果的量化验证；一致执行是设计目标，不能仅凭配置 Skills 与 MCP 就视为已有保证。

[原文](https://claude.com/resources/articles/extending-claude-capabilities-with-skills-mcp-servers)
