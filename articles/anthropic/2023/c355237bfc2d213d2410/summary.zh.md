---
article_id: c355237bfc2d213d2410
source_content_hash: 329ac7e0b9a1fbd304c655f70888268e7c4aa145bd3849294710d963de45b803
generated_at: '2026-11-13T07:41:22+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 683e0b989ca9fc
source_anchor: Features also offer a targeted way to steer models.
validation: schema, Chinese text, exact source anchor, source version
---

# 将语言模型分解为可理解的组成部分

文章介绍用字典学习把神经元激活分解为更易解释的特征：研究在小型 Transformer 中，将含512个神经元的一层拆分为4000多个特征，分别对应 DNA 序列、法律语言等模式。盲评和自动解释测试显示这些特征比单个神经元更易理解，人工激活特征也能产生可预测的行为变化，为从模型内部分析和干预行为提供初步证据。

**阅读价值：**适合建立机制可解释性的基本认识，理解为何神经元的线性组合可能比孤立神经元更适合作为分析单位，以及如何用干预检验解释。

**证据与限制：**实验成功限于小模型，扩展到更大、更复杂的前沿模型仍是后续挑战。特征可解释性和定向干预结果不等于已经完整理解模型，也不能直接证明模型安全。

[原文](https://www.anthropic.com/research/decomposing-language-models-into-understandable-components)
