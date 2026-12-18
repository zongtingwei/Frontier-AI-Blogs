# Sierra 用 Codex 搭建内部 AI 平台 Pinecone 的客户案例

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-04

博客介绍 Sierra 借助 Codex 搭建内部 AI 平台 Pinecone，通过 Codex app server 接入 agent harness，一周内跑通端到端云 agent，上线三个月内公司超过 90% 员工使用。工程师 Allen Chen 用 Codex 完成基于角色的访问控制改造：先生成架构图与数百步计划，再用子 agent 并行产出 pull request，最后由 orchestrator 用浏览器工具在开发环境验证。他估计该工作无 Codex 需约一个季度，实际两天完成，覆盖 80 项权限和超过 100 个 pull request、5 万行代码。

### 用途

了解企业如何复用 Codex 的 agent harness 与 app server 搭建内部平台，以及用计划、并行子 agent、浏览器验证的流程加速大型重构。

### 证据与限制

数据来自 Sierra 与 OpenAI 的客户故事自述，用时估计（两天对比三个月）为当事人估算而非独立测量；结果依赖其具体工程环境，不保证在其他团队复现。

[原文](https://openai.com/business/customer-stories/sierra-internal-ai-codex)
