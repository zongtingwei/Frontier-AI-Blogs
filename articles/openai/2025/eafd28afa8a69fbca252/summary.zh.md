---
article_id: eafd28afa8a69fbca252
source_content_hash: aa4ac8ada305a960e0c1176a20d8677463cbc9b7b07b6fdf1cb67c6a338c7417
generated_at: '2026-11-13T07:09:03+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 9d0b6ded1afef2
source_anchor: Humans made the structural decisions and set the invariants; Codex
  then filled in large amounts of code
validation: schema, Chinese text, exact source anchor, source version
---

# 我们如何借助 Codex 在 28 天内构建 Sora 安卓应用

文章回顾四名工程师借助早期 GPT‑5.1‑Codex，在 28 天内将 Sora 安卓应用从原型推进至公开发布的过程；团队报告消耗约 50 亿 tokens，估计 85% 的代码由 Codex 编写。工程师先确定架构并实现示范功能，再让 Codex 理解现有代码、制定计划和分步执行，同时利用 iOS 与后端实现提供跨平台参考。并行会话加快了编码，也使决策、审查和集成成为瓶颈，架构判断与实际体验测试仍由人负责。

**阅读价值：**为 AI 辅助开发提供具体工作流参考：先建立架构与示例，用 AGENTS.md 保存约束，让实现计划可供审查，并按人工反馈和集成能力控制并行任务数量。

**证据与限制：**工期、代码占比与 99.9% 无崩溃率均为团队自报，缺少对照实验，且项目已有 iOS 应用和后端作为基础，不能据此推算其他团队的提效幅度。文中说明 Sora 产品自 2026 年 4 月 26 日起已不可用，发布及工具可用性描述应按历史语境理解。

[原文](https://openai.com/index/shipping-sora-for-android-with-codex)
