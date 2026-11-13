---
article_id: ff44501d216cdf266561
source_content_hash: 15fede599c852ac4074dcb2e202c23fc015c5d194427aade73193d838742f1d7
generated_at: '2026-11-13T06:22:55+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: d8b9278b977c4a
source_anchor: CI and research jobs check out code two orders of magnitude faster
validation: schema, Chinese text, exact source anchor, source version
---

# Anthropic 如何重新设计源代码管理

文章介绍 Anthropic 为应对智能体编程带来的代码增长，用五个月将单体仓库从 Git 迁移到自研 Scion，并建设配套评审工具。Scion 假设客户端始终在线，通过服务端计算、增量变更集、按需检出与分层缓存减少本地数据负担。官方报告，其 CPU 和内存需求降至此前 Git 镜像基础设施的约二百分之一，代码检出从分钟级缩短至秒级，同时强调工程师仍负责架构取舍与变更意图审查。

**阅读价值：**为超大型单体仓库提供服务端 API、不可变对象缓存、稀疏工作副本和增量派生索引的设计参考，也展示了智能体编程对 CI 与评审流程的影响。

**证据与限制：**性能和开发效率均为 Anthropic 内部报告，工作负载及模型使用预算特殊；Scion 依赖定制评审、搜索和 CI，不是通用 Git 替代品。

[原文](https://www.anthropic.com/research/redesigning-source-control)
