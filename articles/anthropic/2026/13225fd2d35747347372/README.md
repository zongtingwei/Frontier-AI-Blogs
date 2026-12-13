# 构建 Agent：何时将子代理合并进主代理循环

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-22

博客介绍 Claude Platform 上的一项架构经验：在多数企业部署中，用单个代理循环配合渐进披露的技能和工具（先展示简短描述，按需加载完整内容），其质量常优于编排器-子代理设计，且成本和延迟更低。文中列出应保留子代理的三种情况（上下文膨胀导致性能下降、需并行处理任务、指令冲突），并给出分阶段迁移方法：先建立端到端评测集，将子代理转为 MCP 工具和技能后逐一对比评测。

### 用途

可用于评估企业多代理系统的简化方向：先建评测基准，再按耦合度合并领域子代理、把提示词转为 skills、API 调用转为 tools，并由小型中央团队统一维护系统提示词和端到端质量。博客提供的迁移 kit 与 /claude-api 系列 skills（build-eval、prompt-audit、hillclimb、cost-optimize）可辅助执行评测与优化。

### 证据与限制

结论基于 Anthropic Applied AI 团队对若干企业部署的比较和自报数据（如单个客户测得多代理框架比单循环慢约 2 倍），为经验性建议而非系统性实验结论；效果取决于模型能力与具体场景，博客本身强调应逐项测量后决定架构。

[原文](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop)
