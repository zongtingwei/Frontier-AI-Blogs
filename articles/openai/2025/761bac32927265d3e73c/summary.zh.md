---
article_id: 761bac32927265d3e73c
source_content_hash: 906ac6ac7d0baa4ac0dc030468401a48f4cbc4e14b320ad9b14b87baf434e898
generated_at: '2026-12-18T01:56:12+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 906ac6ac7d0baa4ac0dc
source_anchor: help accounting firms save up to 30% of their time and expand capacity
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:56:11+00:00'
  source_content_hash: 906ac6ac7d0baa4ac0dc030468401a48f4cbc4e14b320ad9b14b87baf434e898
  reading_scope: full_text
---

# Basis 基于 OpenAI 模型为会计师事务所构建 AI 记账代理

博客介绍 Basis（2023 年成立）使用 OpenAI o3、o3-Pro、GPT-4.1 和 GPT-5 构建多代理架构，为会计师事务所自动化对账、日记账分录和财务汇总等结构化工作。主管代理现由 GPT-5 协调，按任务复杂度和延迟需求将步骤分派给子代理；快速交互用 GPT-4.1，复杂推理（如意外的交易模式、月末结账等多步流程）用 GPT-5。会计人员可查看每条分录使用的数据、映射理由和系统置信度，从而审查和控制系统输出。

**阅读价值：**了解如何在审计可查性要求高的财务场景中，用多模型路由和内部基准测试来分配任务、验证代理输出，并借助函数调用实现多步流程的实际执行而非仅提出建议。

**证据与限制：**30% 时间节省为使用该产品的会计师事务所自报数据，基准结果来自 Basis 内部测试集；博客为 OpenAI 官方客户案例，未提供独立第三方验证，GPT-5 在其工具调用基准上 100% 成功率仅代表该基准的范围。

[原文](https://openai.com/index/basis)
