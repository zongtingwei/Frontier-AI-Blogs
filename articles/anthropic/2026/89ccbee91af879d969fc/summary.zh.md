---
article_id: 89ccbee91af879d969fc
source_content_hash: 8f7896cb20b9c3773d0ceeb2bfb56a9bd77f97d493e9e831001b5b1d8ad8994e
generated_at: '2026-12-04T12:17:34+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 8f7896cb20b9c3773d0c
source_anchor: a lead agent breaks the job into pieces and hands each one
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:33+00:00'
  source_content_hash: 8f7896cb20b9c3773d0ceeb2bfb56a9bd77f97d493e9e831001b5b1d8ad8994e
  reading_scope: full_text
---

# Claude Managed Agents 支持多智能体协作与结果评分

博客介绍，当时两项功能在 managed-agents-2026-04-01 beta 标头下公测。多智能体编排由主智能体拆分任务并分派给各自配置模型、提示词和工具的专家，在共享文件系统并行工作，可在 Claude Console 追踪分工；Outcomes 则按用户定义的成功标准，由独立评分器检查输出并提出修改要求，再让智能体处理一轮。系统也支持 Webhooks，可定义结果、运行智能体并在完成后收到通知。

**阅读价值：**用于搭建并行专业分工、可审计执行轨迹和按评分标准自动迭代的任务流程。

**证据与限制：**当时仅处于公测阶段；原文未提供质量、成本、速度或评分可靠性的评测。

[原文](https://claude.com/changelog/managed-agents-multiagent-outcomes)
