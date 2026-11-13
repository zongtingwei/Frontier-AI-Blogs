---
article_id: 87477ad8b4769c320a36
source_content_hash: 251096516a324b4f7b36210058bf7f6182f71cb63984c8bebd7eedc5ede7b86c
generated_at: '2026-11-13T07:47:41+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2d24642e800dc8
source_anchor: We then train a reward model (RM) on this dataset to predict which
  output our labelers would prefer.
validation: schema, Chinese text, exact source anchor, source version
---

# 对齐语言模型，使其遵循指令

文章介绍 InstructGPT：先用人工示范进行监督微调，再以输出排序训练奖励模型，最后通过 PPO 优化策略。官方报告，在 API 提示评估中，标注者更偏好 13 亿参数 InstructGPT 而非 1750 亿参数 GPT‑3，前者也较少编造事实、毒性略有下降；训练时混入预训练数据可缓解部分学术任务的性能损失，这些模型当时已成为 API 默认语言模型。

**阅读价值：**系统展示从示范数据、偏好比较到强化学习的训练流程，并提供缓解对齐训练能力损失的具体思路。

**证据与限制：**偏好结果受标注者、客户提示及英语文化背景影响，不代表广泛人群共识；模型仍会产生错误、有害内容，也可能因更遵循指令而更易被滥用。

[原文](https://openai.com/index/instruction-following)
