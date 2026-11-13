# 在生产环境中运行自动模式

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-07

文章通过 Nuro、Gusto 和 Garner Health 的案例，介绍当时已成为 Claude Code 默认设置的 auto mode 如何逐项评估代理动作、拦截潜在危险操作，减少人工审批中断。团队将其用于夜间研究迭代、跨仓库任务和标准化开发流程，同时保留危险命令禁用、受控代理权限、遥测及敏感操作人工核验；官方称，两次中断之间的持续工作时长达到此前默认模式的九倍。

### 用途

为企业部署较长时间自主运行的编码代理提供参考，尤其强调明确评估指标、标准化工作流、权限边界与高影响操作人工检查的配合。

### 证据与限制

效果依据官方评测和客户访谈，九倍持续时长不等于九倍生产率；出现拦截不直接证明拦截准确，案例中的安全性还依赖额外控制，不能仅归因于自动模式。

[原文](https://claude.com/resources/articles/auto-mode-in-production)
