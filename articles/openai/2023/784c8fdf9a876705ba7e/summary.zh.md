---
article_id: 784c8fdf9a876705ba7e
source_content_hash: 73ffc05bb9f10cd2331b3470409e1b996382b16dad85ce089cba9b8ac76abee0
generated_at: '2026-12-18T02:47:04+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 73ffc05bb9f10cd2331b
source_anchor: We use GPT‑4 to automatically write explanations for the behavior of
  neurons in large language models
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:47:04+00:00'
  source_content_hash: 73ffc05bb9f10cd2331b3470409e1b996382b16dad85ce089cba9b8ac76abee0
  reading_scope: full_text
---

# OpenAI 用 GPT-4 自动解释语言模型内部神经元行为

博客介绍 OpenAI 用 GPT-4 自动生成大语言模型中神经元行为的自然语言解释，并对解释质量打分，对 GPT-2 全部 307,200 个神经元给出解释与分数。团队发现 1,000 多个解释得分不低于 0.8 的神经元；通过让 GPT-4 迭代反例、使用更大解释模型、改变被解释模型的激活函数，可以提升得分。

**阅读价值：**读者可了解一种可规模化的自动可解释性研究方法流程，并使用开源的 GPT-2 神经元解释数据集、可视化工具和基于公开模型的解释与评分代码，改进解释生成技术或探索模型内部计算。

**证据与限制：**官方明确指出多数解释得分较差，GPT-4 的解释仍不及人类；方法只解释神经元对原始文本输入的响应，不涉及下游影响和产生行为的机制，高分解释在分布外文本上可能失效；该方法只描述相关性，计算开销大，距离检测不诚实等行为还很远。

[原文](https://openai.com/index/language-models-can-explain-neurons-in-language-models)
