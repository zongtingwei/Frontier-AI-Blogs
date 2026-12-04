# Claude Managed Agents 支持多智能体协作与结果评分

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-06

博客介绍，当时两项功能在 managed-agents-2026-04-01 beta 标头下公测。多智能体编排由主智能体拆分任务并分派给各自配置模型、提示词和工具的专家，在共享文件系统并行工作，可在 Claude Console 追踪分工；Outcomes 则按用户定义的成功标准，由独立评分器检查输出并提出修改要求，再让智能体处理一轮。系统也支持 Webhooks，可定义结果、运行智能体并在完成后收到通知。

### 用途

用于搭建并行专业分工、可审计执行轨迹和按评分标准自动迭代的任务流程。

### 证据与限制

当时仅处于公测阶段；原文未提供质量、成本、速度或评分可靠性的评测。

[原文](https://claude.com/changelog/managed-agents-multiagent-outcomes)
