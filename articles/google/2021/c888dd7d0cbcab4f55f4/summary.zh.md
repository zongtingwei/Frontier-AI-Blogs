---
article_id: c888dd7d0cbcab4f55f4
source_content_hash: 6c900eae23d4206706f9094df7782154f0ad33b8c9070ce5ab538d347cc00d82
generated_at: '2026-11-16T11:07:11+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 6c900eae23d4206706f9
source_anchor: the link between human ratings and Perspective API scores disappears
  once we apply and increase the strength of LM toxicity reduction interventions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:11+00:00'
  source_content_hash: 6c900eae23d4206706f9094df7782154f0ad33b8c9070ce5ab538d347cc00d82
  reading_scope: full_text
---

# 语言模型去毒化的挑战：方法、评估局限与副作用

博客介绍一项研究，测试过滤训练数据、输出过滤和生成引导等去毒化方法，发现组合使用可将RealToxicityPrompts提示下的毒性概率较此前最优降低6倍（非毒性提示下17倍），无提示生成下自动指标降为零。人工评估证实毒性确实下降，但也发现去毒后自动评估（Perspective API）与人工判断脱节，出现大量假阳性。副作用包括语言建模损失上升，以及对非裔美式英语、女性相关文本等特定身份群体文本覆盖的不成比例退化。

**阅读价值：**提醒研究者在评估LM毒性时不能只依赖自动指标，需结合人工判断，并用多个指标（主题覆盖、方言覆盖等）综合衡量去毒化的代价，避免对边缘化群体表现的不成比例损害。

**证据与限制：**毒性判断具有主观性，依赖评估者背景与语境；结果基于特定模型与当时的数据集，AAE与特定子群的退化幅度不必然推广到其他模型或方法。

[原文](https://deepmind.google/blog/challenges-in-detoxifying-language-models)
