# Sentry 用 Claude Managed Agents 构建从诊断到 PR 的自动修复流程

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

博客介绍 Sentry 如何基于 Claude Managed Agents 扩展其调试 agent Seer：Seer 用 Claude 分析遥测数据完成根因分析（RCA），再交给运行在 Managed Agents 上的 Claude agent 规划方案、修改代码并提交 PR。官方报告称其可年处理超 100 万条 RCA，每月对超 60 万个 PR 提供近乎即时的审查，一名工程师数周内完成初始集成，并免除了自建 agent 运行时和沙箱的运维负担。安全方面，Sentry 通过 Vertex AI 调用 Claude 以满足数据驻留要求。

### 用途

了解企业如何借助托管 agent 运行时把 bug 诊断自动延伸到可合并的 pull request，以及通过 Vertex AI 处理数据驻留的实践思路，可作为构建类似调试到修复自动化工作流的参考。

### 证据与限制

本文为 Anthropic 发布的客户案例，数据（年 100 万 RCA、月 60 万 PR、数周上线）来自 Sentry 自报或官方陈述，无独立验证；文中未说明 PR 合并率、代码正确性等质量指标。

[原文](https://claude.com/customers/sentry)
