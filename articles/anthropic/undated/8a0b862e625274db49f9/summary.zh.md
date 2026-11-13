---
article_id: 8a0b862e625274db49f9
source_content_hash: 363d19c0ff483d7fb70c84c3f7c5281cb9f8638d06424653044ba0d0b0ae857b
generated_at: '2026-11-13T08:05:21+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 331f57ef9e3257
source_anchor: A “council of agents” that includes both Claude and Gemini reviews
  the code from different perspectives
validation: schema, Chinese text, exact source anchor, source version
---

# Delivery Hero 如何借助 Claude 让代理每天合并逾百个拉取请求

案例介绍 Delivery Hero 通过 Google Cloud 与 LiteLLM 统一模型接入，并以 Claude Opus 4.5 为主要编码模型构建 Herogen。该代理接收 Jira 任务、编写代码并迭代测试，经过多模型评审和人工最终检查后完成交付；企业报告每天合并逾百个拉取请求，约占总量的9%，分配任务成功率为85%。文章还介绍其跨仓库维护应用，以及 Claude Code 对探索性开发的辅助作用。

**阅读价值：**为大型工程组织设计统一模型入口、任务代理、多模型评审和人工验收流程提供实践参考，尤其适用于跨仓库配置更新与重构。

**证据与限制：**效率与成功率来自企业案例自报，未提供独立评测或完整任务难度分布；合并数量不等于代码质量，扩展部署与后续集成功能属于当时计划。

[原文](https://claude.com/customers/delivery-hero)
