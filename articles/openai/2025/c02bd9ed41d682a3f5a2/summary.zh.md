---
article_id: c02bd9ed41d682a3f5a2
source_content_hash: cb2611b424c7a8357225597aa86ee9bd0426fd5c9ad2807c42b865ea5426839d
generated_at: '2026-11-13T07:30:31+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: a9e15ea3aff9fd
source_anchor: The models use tools in their chains of thought to augment their capabilities
validation: schema, Chinese text, exact source anchor, source version
---

# OpenAI o3 与 o4-mini 系统卡介绍

该页概述 o3 与 o4-mini 如何结合推理、视觉分析和工具调用，并通过大规模强化学习及审慎对齐处理潜在不安全请求。官方称，这是首次依照第二版 Preparedness Framework 发布模型与系统卡；安全咨询组审阅后判断，两款模型在生物与化学、网络安全、AI 自我改进三个跟踪类别中均未达到 High 门槛。

**阅读价值：**帮助读者了解这份系统卡的模型范围、主要安全训练思路和风险分类结论，并定位 Codex 与 Operator 的补充材料入口。

**证据与限制：**给定文本仅为概述，没有详细评测方法、数据或失败案例；低于框架门槛属于特定评估结论，不代表不存在风险，也不能推断链接中补充材料的具体结果。

[原文](https://openai.com/index/o3-o4-mini-system-card)
