---
article_id: 8befc30ac765ba8adae6
source_content_hash: 389ff599df6c5d3d2c8e06acc8729cd169b1f2d8b5d754142ce4ecac19cbb26d
generated_at: '2026-12-31T05:26:25+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 389ff599df6c5d3d2c8e
source_anchor: Skills over MCP is generally available in Claude and Claude Code, on
  by default for Pro, Max, and Ultra plans.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-31T05:26:24+00:00'
  source_content_hash: 389ff599df6c5d3d2c8e06acc8729cd169b1f2d8b5d754142ce4ecac19cbb26d
  reading_scope: full_text
---

# MCP 服务器可随工具发布 Skills、运行任务等 Claude 新功能

官方宣布 Skills over MCP 在 Claude 和 Claude Code 中正式可用，MCP 服务器可随工具一同发布技能，Claude 仅在需要时加载技能以降低上下文占用，技能随服务器更新，用户无需额外安装。同时 Tasks 与 Elicitation 正式可用：Tasks 让服务器在后台运行耗时操作，Claude 可继续工作并在完成后取回结果；Elicitation 允许服务器在执行中通过表单或链接暂停请求用户输入，如 Supabase 在创建付费项目或执行破坏性 SQL 前确认成本。File Uploads 扩展即将推出，可将 PDF、表格和图像直接传给服务器而不经过上下文窗口。

**阅读价值：**开发者可按文档为 MCP 服务器添加 Skills、Tasks、Elicitation 和 File Uploads 支持，这些功能属于开放 MCP 规范及扩展，在任意兼容客户端均可用；用户可了解 Shopify、HubSpot、Atlassian 等连接器如何利用这些能力处理多步骤工作。

**证据与限制：**文中提到的效果与用例为博客介绍与厂商自述（如 Tool search 可在多服务器设置中削减超过 85% 的工具定义上下文占用），File Uploads 在发布时尚未全面推出；各功能的计划覆盖范围不同，Skills over MCP 对 Pro、Max、Ultra 默认开启，Team 和 Enterprise 默认关闭，需组织自行开启。

[原文](https://claude.com/resources/articles/skills-over-mcp-tasks-and-more)
