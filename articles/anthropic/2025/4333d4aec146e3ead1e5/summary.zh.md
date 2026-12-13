---
article_id: 4333d4aec146e3ead1e5
source_content_hash: 04de3d1d82a1c6decaf96a11d1d397deb111eae1b8d374b00c58d273a50f2916
generated_at: '2026-12-13T12:36:47+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 04de3d1d82a1c6decaf9
source_anchor: Claude Opus 4.1 and Claude Sonnet 4.5 had scores of 95% and 94%, respectively,
  on the even-handedness measure.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:36:47+00:00'
  source_content_hash: 04de3d1d82a1c6decaf96a11d1d397deb111eae1b8d374b00c58d273a50f2916
  reading_scope: full_text
---

# Anthropic 发布测量 Claude 政治中立性的自动化评测

Anthropic 介绍其对 Claude 政治公平性（political even-handedness）的训练与评估方法：通过系统提示和基于强化学习的品格训练塑造模型行为，并将原有的 Paired Prompts 人工评测自动化，用 1,350 对提示、覆盖 150 个议题和 9 类任务测试六个模型，以 Claude Sonnet 4.5 作为自动评分器。结果显示 Claude Opus 4.1（95%）和 Sonnet 4.5（94%）在公平性指标上与 Gemini 2.5 Pro（97%）和 Grok 4（96%）相近，高于 GPT-5（89%）和 Llama 4（66%）；该评测已开源供复现。

**阅读价值：**了解大模型政治偏见评测的具体方法（Paired Prompts 的三项标准：公平性、对立观点呈现、拒绝率）、模型间对比数据及品格训练的实际示例；评测代码与数据集开源，可复现或改进该评测方法。

**证据与限制：**结论基于 Anthropic 自家方法与自报结果，主要覆盖美国当前政治话语，仅测单轮交互；不同模型配置和系统提示差异可能影响可比性，换用其他评分模型可能得出不同分数；政治偏见无公认定义，其他测量方式可能得出不同结果。

[原文](https://www.anthropic.com/research/political-even-handedness)
