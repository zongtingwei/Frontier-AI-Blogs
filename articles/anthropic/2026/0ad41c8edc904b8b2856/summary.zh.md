---
article_id: 0ad41c8edc904b8b2856
source_content_hash: 834f9b81b5ebd5f2355b3469f325c6b73554763c64f94b32e62effe58af09bf0
generated_at: '2026-12-23T01:39:17+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 834f9b81b5ebd5f2355b
source_anchor: turns off in the Claude Code CLI, Claude Desktop, and VS Code
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:39:16+00:00'
  source_content_hash: 834f9b81b5ebd5f2355b3469f325c6b73554763c64f94b32e62effe58af09bf0
  reading_scope: full_text
---

# Claude Code 实验性 advisor 功能将于 2027 年 1 月默认关闭

官方更新日志宣布：自 2027 年 1 月 5 日起，实验性 advisor 功能将在 Claude Code CLI、Claude Desktop 和 VS Code 中默认关闭，适用于通过 Anthropic 自有 API 和应用使用 Claude Code 的场景（AWS Marketplace 上的 Claude Enterprise 除外）。关闭原因是模型能力提升后，多数任务不再需要第二个模型的输入；仍需更强模型复核时，可让 Claude 调用该模型的 subagent。在关闭前，用户可通过环境变量重新开启 advisor，开启后其调用计入套餐用量限制或按计划计费。

**阅读价值：**帮助使用 Claude Code 的开发者了解 advisor 功能的关闭时间表和适用范围，以便在依赖该功能时提前切换到 subagent 方案或配置环境变量。

**证据与限制：**信息仅来自该更新日志，属官方计划性变更；环境变量重新开启为当时提供的临时措施，advisor 调用按套餐计费或计入用量限制，具体计费随套餐与 advisor 模型而异。

[原文](https://claude.com/changelog/claude-code-advisor-turns-off-by-default)
