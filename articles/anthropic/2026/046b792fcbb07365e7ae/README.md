# Claude Managed Agents 增加会话支出上限

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-07

博客介绍，Claude Managed Agents 会话可设置按 list rates 计算的硬性支出预算；达到上限后，会话以 `budget_reached` 为停止原因暂停，不再发起新的模型请求。会话还可配置能力不低于 agent 自身模型的 advisor，在主线程规划或最终审查等轮次中接受咨询，费用按 advisor 费率计算。`inference_geo` 可按 agent 或会话指定推理位置，挂载仓库 `.claude/skills` 中的 skills 会在会话启动时被发现。

### 用途

可用于限制长时会话的预算敞口、在关键环节引入顾问复核，并集中管理推理区域和仓库技能配置。

### 证据与限制

原文未说明预算暂停的时延、支持的地域或 advisor 能力判定方式；预算按 list rates 计算，顾问咨询另计费，不能把上限理解为所有相关成本的统一封顶。

[原文](https://claude.com/changelog/managed-agents-session-spend-limits)
