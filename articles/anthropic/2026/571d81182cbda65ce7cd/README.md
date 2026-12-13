# Claude Code 推出 Code Review：多智能体 Pull Request 深度代码审查

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-03-09

博客介绍 Code Review 功能：每个 PR 打开时派出一组并行运行的 agent 查找、验证并按严重程度排序 bug，结果以总览评论加行内评论形式给出。Anthropic 内部数据显示，获得实质审查意见的 PR 比例从 16% 升至 54%；超 1000 行的大 PR 中 84% 有发现，平均 7.5 个问题，小于 50 行的 PR 为 31%、平均 0.5 个，不到 1% 的发现被工程师标记为错误。平均审查约 20 分钟，按 token 计费，平均 15–25 美元，现已向 Team 和 Enterprise 计划开放。

### 用途

了解多智能体代码审查的工作流程、实测效果数据和成本水平，可用于评估是否在团队中启用，以及与开源 Claude Code GitHub Action 的取舍；管理员可参考月度支出上限、按仓库启用和分析面板等成本控制方式。

### 证据与限制

数据来自 Anthropic 自报的内部使用情况与早期客户案例，效果随 PR 规模差异较大；产品处于当时阶段，具体定价与可用计划可能随时间变化。Code Review 不会批准 PR，合并决策仍由人工负责。

[原文](https://claude.com/resources/articles/code-review)
