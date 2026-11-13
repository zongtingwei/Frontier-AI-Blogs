---
article_id: 0946f0572a4879141749
source_content_hash: e50f8765b3bc504e3ac1232b77d29948bab2d6ed272cb5d6069d1d5fe6351548
generated_at: '2026-11-13T08:15:43+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 83a856109ef163
source_anchor: Using a sparse autoencoder, we extract a large number of interpretable
  features from a one-layer transformer.
validation: schema, Chinese text, exact source anchor, source version
---

# 走向单义性：用字典学习分解语言模型

研究使用稀疏自编码器，将单层 Transformer 中含512个神经元的 MLP 激活分解为更易解释的特征，重点分析其中一次训练得到的4,096个特征。人工与自动评估显示，这些特征比单个神经元更易解释；消融及固定特征激活的实验表明，部分特征能影响阿拉伯文字、base64等内容的预测与生成。研究还观察到字典扩大时的特征分裂、不同随机种子模型间的相似特征，以及通过生成词元相互衔接的类有限状态机行为。

**阅读价值：**为机制可解释性研究提供从激活分解、特征解释到因果干预的实验范例；训练细节与可视化有助于研究者参考稀疏自编码器的配置、失活单元重采样及特征验证方法。

**证据与限制：**核心实验限于小型单层模型，跨模型定量比较主要使用相同架构和数据、不同随机种子的模型。弱激活仍可能存在多义性，详细案例经过挑选，整体评估排除了失活和超低密度特征；恢复损失贡献不等于完整解释模型，向前沿模型扩展的成本与有效性仍待验证。

[原文](https://transformer-circuits.pub/2023/monosemantic-features/index.html)
