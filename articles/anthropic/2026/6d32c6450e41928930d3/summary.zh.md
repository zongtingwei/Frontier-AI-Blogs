---
article_id: 6d32c6450e41928930d3
source_content_hash: 0c089a4ba91c7b03536eceefb7598061499364d0266780eb77fe2a83d0a4ab0e
generated_at: '2026-11-13T06:11:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2cd452fd327a74
source_anchor: A higher price per token doesn't always mean a higher cost per task,
  or a better result.
validation: schema, Chinese text, exact source anchor, source version
---

# 开发时该选哪款 Claude：Fable、Opus、Sonnet 还是 Haiku？

文章给出当时 Claude 模型选型指南，建议多数编程与知识工作从 Opus 5.5 的 medium 推理强度起步，再按任务复杂度选择 Sonnet、Haiku 或 Fable。它强调先提供可自动验证的结果检查，再调整推理强度或升级模型，并结合单任务成本、延迟、缓存与上下文评估方案。文中还讨论子智能体分工、跨模型思考记录兼容及 API 迁移约束。

**阅读价值：**提供可执行的选型评估流程：抽取真实任务、定义通过标准、比较多个模型和推理强度的完成成本，再以影子流量验证。

**证据与限制：**价格、模型别名和接口规则均为文章当时状态；性能比较来自特定公开或内部评测，不能直接外推到所有任务，多模型与顾问模式也未必优于单模型。

[原文](https://claude.dev/blog/which-claude-model-should-you-build-with)
