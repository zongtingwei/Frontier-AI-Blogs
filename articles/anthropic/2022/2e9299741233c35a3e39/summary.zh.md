---
article_id: 2e9299741233c35a3e39
source_content_hash: 227253f8041c09cb88f2d5a2d2dd6a9d6f217755a78d3c455efc409541e81f11
generated_at: '2026-11-13T08:34:46+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 3774c0acd52b1f
source_anchor: to investigate how and when models represent more features than they
  have dimensions.
validation: schema, Chinese text, exact source anchor, source version
---

# 特征叠加的玩具模型

研究使用在稀疏特征合成数据上训练的小型 ReLU 网络，考察模型如何以及何时表示超过自身维度数量的特征，并将这一现象称为叠加。摘要指出，特征稀疏时，叠加能够实现超出线性模型的压缩，但会引入需要非线性过滤处理的特征干扰。

**阅读价值：**为理解神经网络如何在有限维度中容纳更多特征，以及压缩与干扰之间的关系提供概念参考。

**证据与限制：**所给文本仅为简短摘要，研究对象是合成数据上的小型网络，未提供大型实际模型的验证结果。

[原文](https://www.anthropic.com/research/toy-models-of-superposition)
