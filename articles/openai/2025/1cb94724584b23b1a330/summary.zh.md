---
article_id: 1cb94724584b23b1a330
source_content_hash: 441bdcb449e549b70790f616b88956362dd36eb9acd267ded6546970649d92ef
generated_at: '2026-11-13T06:36:15+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: f3f2cd6702953d
source_anchor: These models outperform GPT‑4o and GPT‑4o mini across the board, with
  major gains in coding
validation: schema, Chinese text, exact source anchor, source version
---

# 在 API 中推出 GPT‑4.1

文章介绍当时通过 API 发布的 GPT‑4.1、mini 和 nano，均支持最多百万 token 上下文，重点改进编码、指令遵循与长上下文理解。官方报告 GPT‑4.1 在 SWE-bench Verified 达到54.6%，并介绍面向多轮指代检索的 OpenAI-MRCR 和多跳推理的 Graphwalks。文章还列出不同型号的成本与延迟定位，以及合作企业的内部测试案例。

**阅读价值：**适合了解这一代模型的能力取舍，并参考其评测设计，为代码修改、文档检索与多跳推理分别设置验证任务。

**证据与限制：**SWE-bench 分数排除了500题中的23题，若计为失败则为52.1%；结果依赖提示和工具配置。企业案例属于内部自报，百万上下文容量不保证复杂推理准确，价格与可用性均为当时信息。

[原文](https://openai.com/index/gpt-4-1)
