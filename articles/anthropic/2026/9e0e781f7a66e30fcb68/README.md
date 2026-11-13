# 为任务定制执行框架：Claude Code 动态工作流

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-02

文章介绍 Claude Code 当时推出的动态工作流：由模型编写 JavaScript 编排子智能体，为具体任务选择模型、独立上下文及 worktree 隔离。作者总结分类路由、并行拆分汇总、对抗核验、候选筛选和循环探索等模式，用于调试、研究、迁移与任务分流，以缓解提前结束、自我偏好和目标漂移。文章同时强调协调成本与 token 开销，建议优先用于复杂且高价值的任务。

### 用途

为多智能体流程设计提供可复用模式，尤其适合将执行与独立核验分开，并为重复任务设置停止条件、资源预算和权限隔离。

### 证据与限制

内容主要是作者的初步实践经验，最佳做法仍在形成；未给出系统对照评测，不能据此认定多智能体普遍优于单智能体或一定降低成本。

[原文](https://claude.dev/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code)
