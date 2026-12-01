---
article_id: af6f245f558be2b21504
source_content_hash: 5dc013e616cf02e9d4e8fe6d850252e70b220fa44d2b2bc3a06a8e4f100da9ee
generated_at: '2026-12-01T04:38:14+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5dc013e616cf02e9d4e8
source_anchor: while finishing tasks 19% faster and using 24% less quota
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-01T04:38:13+00:00'
  source_content_hash: 5dc013e616cf02e9d4e8fe6d850252e70b220fa44d2b2bc3a06a8e4f100da9ee
  reading_scope: full_text
---

# Varun Mohan 访谈：Google Antigravity 中的智能体如何重塑软件工程

Google Antigravity 负责人 Varun Mohan 介绍其团队在 Antigravity 中推出的 Gemini 4 Neon、Hydrogen 和 Carbon 模型，以及 Orchestrator、/swarm 和 Remote Agents 等智能体功能。Orchestrator 在单个任务内动态切换 Carbon 与 Hydrogen：官方报告称在 Terminal-Bench 4.0 上接近 Carbon 的成功率，同时完成任务快 19%、配额少用 24%。/swarm 在隔离工作区并行协调多个智能体并配备验证智能体，Swarm UI 提供消息板和轨迹图供实时查看和干预。

**阅读价值：**了解多模型动态编排、并行多智能体工作流的具体设计思路，以及让代码库更易被智能体验证的实践建议：快速确定性测试、清晰的编译和 lint 信号、可复用的技能与活文档等工程规范。

**证据与限制：**效率和评测数字为 Google 官方自报结果，文中未提供可独立复核的评测细节；关于智能体工作方式的论述属作者个人观点，实际效果取决于具体代码库条件。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/google-antigravity-varun-mohan)
