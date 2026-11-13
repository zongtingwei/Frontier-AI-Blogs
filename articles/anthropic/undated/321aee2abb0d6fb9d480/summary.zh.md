---
article_id: 321aee2abb0d6fb9d480
source_content_hash: fae9ac1514a8e13ac0073cb2e0aa9741b2d2cc5f07e0cbc0ee912c5c84dacf4d
generated_at: '2026-11-13T06:48:55+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 6d09fb15e0dc43
source_anchor: When features are sparse, superposition allows compression beyond what
  a linear model would do
validation: schema, Chinese text, exact source anchor, source version
---

# 叠加的玩具模型：稀疏特征如何共享神经网络维度

研究使用合成稀疏数据训练小型 ReLU 网络，展示模型可通过非正交方向表示多于隐藏维度的特征，并以非线性过滤部分干扰，这一现象称为叠加。实验与简化理论分析揭示，稀疏度和特征重要性会推动表示策略发生相变，形成多种几何结构及单义、多义神经元。作者还展示了叠加状态下的绝对值计算，并讨论其对特征识别、对抗脆弱性和模型安全分析的影响。

**阅读价值：**为理解“一个神经元不等于一个概念”提供可复现实验与分析框架，对研究稀疏表示、字典学习及机械可解释性具有参考价值。

**证据与限制：**主要证据来自小型网络和人工设定的特征分布；几何结构、训练动态及对抗现象能否推广到真实大型模型仍不确定，绝对值实验也不能证明任意计算都可在叠加中实现。

[原文](https://transformer-circuits.pub/2022/toy_model/index.html)
