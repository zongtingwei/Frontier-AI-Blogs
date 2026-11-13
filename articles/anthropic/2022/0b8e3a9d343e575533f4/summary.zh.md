---
article_id: 0b8e3a9d343e575533f4
source_content_hash: ac2de92e918d2009567920afbd21c3bce106f27c524af8f4dd1a66734175f971
generated_at: '2026-11-13T08:34:46+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 3774c0acd52b1f
source_anchor: as measured by randomized and blinded experiments. We then study our
  SoLU models
validation: schema, Chinese text, exact source anchor, source version
---

# Softmax Linear Units：提高神经元可解释性的激活函数

研究将激活函数替换为 Softmax Linear Unit（SoLU），通过随机化盲测发现，MLP 层中能在快速检查下对应人类可理解概念、短语或类别的神经元比例显著提高，而模型性能代价很小或没有。作者同时发现支持特征叠加假说的证据：部分特征更易解释，可能伴随其他特征被隐藏、变得更难解释。

**阅读价值：**为探索架构选择如何影响神经元可解释性提供研究参考，也提示应同时检查可见特征与被隐藏的信息。

**证据与限制：**神经元更易被人理解不等于模型整体透明；摘要保留了对性能代价与特征隐藏机制的谨慎判断，未提供完整量化结果。

[原文](https://www.anthropic.com/research/softmax-linear-units)
