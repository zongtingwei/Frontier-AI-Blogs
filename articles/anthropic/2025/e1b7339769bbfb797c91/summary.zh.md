---
article_id: e1b7339769bbfb797c91
source_content_hash: af4b8ce92bd01bb8a9844043443e54928088dd500732a40e581b56a5296d8d55
generated_at: '2026-12-13T12:36:24+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: af4b8ce92bd01bb8a984
source_anchor: 'MCP handles connectivity: secure, standardized access to external
  systems.'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:36:24+00:00'
  source_content_hash: af4b8ce92bd01bb8a9844043443e54928088dd500732a40e581b56a5296d8d55
  reading_scope: full_text
---

# Skills 与 MCP 如何配合扩展 Claude 能力的官方说明

博客介绍 Claude Skills 与 Model Context Protocol (MCP) 的分工：MCP 提供对外部工具和数据的安全连接，Skills 提供流程知识，教会 Claude 如何按团队工作流使用这些连接。文章以 Notion 会议准备和金融可比公司分析为例说明组合用法，指出一个 Skill 可协调多个 MCP 服务器，并提醒注意两者指令冲突（如 JSON 与 markdown 格式不一致）时应让 MCP 管连接、Skills 管流程和展示。

**阅读价值：**帮助开发者判断何时用 Skills（多步骤工作流、一致性要求、沉淀团队知识）、何时用 MCP（实时数据访问、外部系统操作、文件与 API 集成），并可参照文中的对比表和两个示例工作流设计自己的 agent 架构。

**证据与限制：**内容为官方产品文档，示例（Notion 会议准备、金融分析技能）为博客当时介绍的用法，实际功能与可用技能可能随版本更新变化；文中未提供独立评测数据。

[原文](https://claude.com/resources/articles/extending-claude-capabilities-with-skills-mcp-servers)
