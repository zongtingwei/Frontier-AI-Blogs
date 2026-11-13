---
article_id: ea7cfd31aaf21dbe86ca
source_content_hash: 7d271284dceaffb5cf1f5e2c3eaf74dceec6aa50e91a39b693575f5ca73ef6dc
generated_at: '2026-11-13T07:28:24+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 384e15a485e2cb
source_anchor: Our Research system uses a multi-agent architecture with an orchestrator-worker
  pattern, where a lead agent coordinates
validation: schema, Chinese text, exact source anchor, source version
---

# 我们如何构建多智能体研究系统

文章介绍 Claude Research 从原型走向生产的多智能体架构：主智能体拆解问题，并行子智能体搜索并压缩信息，再汇总结果、补充引用。官方报告，该系统在内部研究评测中较单智能体表现提升90.2%，但多智能体的 token 消耗约为普通聊天的15倍。文章同时总结任务委派、工具设计、结果评估、检查点恢复和部署协调的工程经验，强调其适合高价值、可并行的信息研究。

**阅读价值：**为搭建研究型智能体提供可操作参考，包括明确子任务边界、按复杂度分配预算、结合自动与人工评估，以及保存中间状态以恢复长任务。

**证据与限制：**性能提升来自官方内部评测，不能视为所有任务的通用增益；高 token 成本、同步等待和智能体协调能力限制了其在强依赖、共享上下文任务中的适用性。

[原文](https://www.anthropic.com/research/multi-agent-research-system)
