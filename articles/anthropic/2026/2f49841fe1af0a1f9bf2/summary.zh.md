---
article_id: 2f49841fe1af0a1f9bf2
source_content_hash: ab698ade3bf5691dd54af5195cb5a822f7b0e430f1e74ca9feaff32b1e388f09
generated_at: '2026-11-13T07:04:41+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ef32a280df29c5
source_anchor: Skills are folders containing instructions, scripts, and resources
  that Claude discovers and loads dynamically
validation: schema, Chinese text, exact source anchor, source version
---

# 理解 Skills：与提示词、Projects、MCP 和子智能体的区别

文章将 Claude 的工作流组件分为五类：Skills 保存可复用的流程知识，提示词提供即时指令，Projects 承载项目背景，子智能体独立执行任务，MCP 连接外部工具和数据。Skills 采用渐进式加载，先读取元数据，再按需加载完整说明、脚本和资源。文章通过竞争研究示例展示这些组件如何组合，并建议把跨对话反复使用的操作规范整理成 Skills。

**阅读价值：**帮助开发者区分知识复用、项目上下文、工具连接和任务隔离的职责，减少重复提示及组件选择上的混淆。

**证据与限制：**这是当时 Claude 生态的功能与设计说明，套餐、上下文容量和入口具有版本依赖；示例用于解释组合方式，未提供可靠性或效率的对照验证。

[原文](https://claude.com/resources/articles/skills-explained)
