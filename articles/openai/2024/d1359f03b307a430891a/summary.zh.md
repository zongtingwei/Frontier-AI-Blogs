---
article_id: d1359f03b307a430891a
source_content_hash: 2ed4e3b68f9a6f217a2821a00991240b87130b1a9c8930994281bd7464a46417
generated_at: '2026-12-19T06:32:52+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2ed4e3b68f9a6f217a28
source_anchor: a new large language model trained with reinforcement learning to perform
  complex reasoning
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:32:52+00:00'
  source_content_hash: 2ed4e3b68f9a6f217a2821a00991240b87130b1a9c8930994281bd7464a46417
  reading_scope: full_text
---

# OpenAI 介绍 o1：用强化学习训练的推理模型

博客介绍 OpenAI o1，通过大规模强化学习训练模型在回答前生成内部思维链。官方报告称 o1 在 Codeforces 竞赛编程达 89 百分位，2024 AIME 单样本平均解出 74% 的题目，GPQA diamond 上超过受聘博士专家的表现。性能随训练时和测试时计算量增加而平滑提升。

**阅读价值：**可用于了解推理模型与 GPT-4o 的评测差距、思维链强化学习的训练思路，以及基于测试时选择策略的 IOI 编程评测方法，适合对比模型推理能力和安全评估设计参考。

**证据与限制：**数据来自 OpenAI 自报评测结果，o1-preview 为 2024 年 9 月发布的早期版本，官方已宣布从 API 退役；博士成绩仅限 GPQA 部分题目，不代表全面超过博士能力；o1 在部分自然语言任务上不如 GPT-4o，且原始思维链不向用户展示，只提供摘要。

[原文](https://openai.com/index/learning-to-reason-with-llms)
