# Datadog 用 Codex 做系统级代码审查以预防事故

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-01-09

Datadog 的 AI DevX 团队将 Codex 集成到大型仓库的每个 pull request 中自动审查，并通过事故回放框架验证：在重放历史事故相关的 PR 时，Codex 找出超过 10 个（约 22% 的被检事故）工程师确认其反馈会有帮助的案例，多于其他被评估工具。博客介绍当时超过 1,000 名工程师日常使用，Codex 能发现与未改动模块的交互、跨服务耦合的测试缺口和有下游风险的 API 契约变更。

### 用途

了解在大型分布式系统代码库中将 AI 审查代理落地的方法：先试点收集工程师反馈，再用历史事故回放客观验证有效性，可作为设计 AI 代码审查与评测流程的参考。

### 证据与限制

数据来自 Datadog 对 OpenAI Codex 的企业自述与内部评估，事故回放结果基于少量历史事故样本，且属单一公司案例，不构成第三方独立验证。

[原文](https://openai.com/index/datadog)
