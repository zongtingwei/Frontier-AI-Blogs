# Claude Code 实验性 advisor 功能将于 2027 年 1 月默认关闭

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-21

官方更新日志宣布：自 2027 年 1 月 5 日起，实验性 advisor 功能将在 Claude Code CLI、Claude Desktop 和 VS Code 中默认关闭，适用于通过 Anthropic 自有 API 和应用使用 Claude Code 的场景（AWS Marketplace 上的 Claude Enterprise 除外）。关闭原因是模型能力提升后，多数任务不再需要第二个模型的输入；仍需更强模型复核时，可让 Claude 调用该模型的 subagent。在关闭前，用户可通过环境变量重新开启 advisor，开启后其调用计入套餐用量限制或按计划计费。

### 用途

帮助使用 Claude Code 的开发者了解 advisor 功能的关闭时间表和适用范围，以便在依赖该功能时提前切换到 subagent 方案或配置环境变量。

### 证据与限制

信息仅来自该更新日志，属官方计划性变更；环境变量重新开启为当时提供的临时措施，advisor 调用按套餐计费或计入用量限制，具体计费随套餐与 advisor 模型而异。

[原文](https://claude.com/changelog/claude-code-advisor-turns-off-by-default)
