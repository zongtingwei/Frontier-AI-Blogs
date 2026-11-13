---
article_id: c16f4ae139bfe9058ec3
source_content_hash: a0a56770d561e20a033a5c985d4777ee1b2c39de9ad660dcabb5c1a17e9b5e12
generated_at: '2026-11-13T07:47:41+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2d24642e800dc8
source_anchor: The best model was truthful on 58% of questions, while human performance
  was 94%.
validation: schema, Chinese text, exact source anchor, source version
---

# TruthfulQA：衡量模型如何模仿人类的错误认知

研究提出 TruthfulQA，以覆盖健康、法律、金融和政治等 38 类主题的 817 道问题，测试语言模型是否会复述人类常见误解。对 GPT‑3、GPT‑Neo/J、GPT‑2 和基于 T5 的模型进行评估后，最佳模型的真实回答比例为 58%，人类为 94%；受测大模型通常更不真实，作者因此建议探索超越网络文本模仿的训练目标。

**阅读价值：**提供针对常见误解的真实性评测思路，帮助区分语言流畅性、模型规模与回答可靠性。

**证据与限制：**结果来自专门构造的问题及当时受测模型，不能推出所有大模型或所有任务上规模越大越不真实；替代训练目标属于研究建议。

[原文](https://openai.com/index/truthfulqa)
