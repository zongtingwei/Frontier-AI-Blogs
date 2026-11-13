---
article_id: 9cedaf08061ba8cfb95f
source_content_hash: 85333d5428c976aac5a2e45a34c379f47266b313b9425f2e17b8a6fb4961dd82
generated_at: '2026-11-13T07:45:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 6c65d6c471e201
source_anchor: We find a strong double descent phenomenon, in which repeated data
  can lead test loss to increase
validation: schema, Chinese text, exact source anchor, source version
---

# 重复数据学习的缩放规律与机制解释

研究在多数数据唯一、少量数据多次重复的设置下训练语言模型，发现明显双下降现象：特定重复频率会使训练中期测试损失上升。一个例子中，将0.1%的数据重复100次，可使8亿参数模型退化到4亿参数模型的表现；研究还观察到复制能力及归纳头等泛化相关结构受损，提出记忆占用模型容量可能解释这种退化。

**阅读价值：**为评估数据去重和高质量样本重复加权策略提供参考，并将性能变化与模型内部机制联系起来。

**证据与限制：**容量被记忆占用是作者提出的机制假说，不能视为已确立的普遍因果解释；具体退化程度取决于实验中的重复频率与训练设置。

[原文](https://www.anthropic.com/research/scaling-laws-and-interpretability-of-learning-from-repeated-data)
