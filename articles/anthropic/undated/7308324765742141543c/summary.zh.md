---
article_id: 7308324765742141543c
source_content_hash: d7a05254425f6de6be063a79366467c9583c789ca4e9b04c9264ef485351c59c
generated_at: '2026-11-13T08:08:14+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 7d8bf8bae449bd
source_anchor: Atlassian put Claude behind the workloads where the cost of a wrong
  answer is highest.
validation: schema, Chinese text, exact source anchor, source version
---

# Atlassian 如何借助 Claude 与 Google Cloud 构建可信团队智能体

文章介绍 Atlassian 在 Google Cloud 上搭建多模型平台，让 Claude 承担复杂、长时间运行的任务，并用于 Rovo Chat、CLI、Max 等体验。平台按团队评测的质量与成本选择模型，通用客户智能体默认使用 Gemini Flash，复杂任务则结合 Claude、Teamwork Graph 上下文及管理员控制的运行环境。官方案例报告，客户业务流程单月运行超过五百万个智能体，并展示了从 Jira 看板生成视频的内部演示。

**阅读价值：**为企业设计模型路由、业务上下文接入和智能体权限管理提供架构参考，也展示了依据任务复杂度分配模型的实践。

**证据与限制：**运行规模和质量、成本改善均为企业自报，缺少可复核评测；五百万个智能体并非全部由 Claude 驱动。Rovo Max 当时处于早期访问阶段，内部演示不能代表普遍可靠性。

[原文](https://claude.com/customers/atlassian)
