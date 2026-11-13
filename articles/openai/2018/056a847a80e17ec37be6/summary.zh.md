---
article_id: 056a847a80e17ec37be6
source_content_hash: ca02f6dcce6f117d9ff72e28b9a88053c8481265e4deaca87cc61401e9708f0b
generated_at: '2026-11-13T08:35:04+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: d22ca92dcc104e
source_anchor: updating the initial parameters towards the final parameters learned
  on that task.
validation: schema, Chinese text, exact source anchor, source version
---

# Reptile：可扩展的元学习算法

文章介绍元学习算法 Reptile：反复抽取任务，在任务上执行多步优化，再将共享初始参数移向该任务训练后的参数，从而学习便于少样本适应的初始化。算法不需要展开优化计算图或计算二阶导数，与一阶 MAML 的更新密切相关；作者报告其在 Omniglot 和 Mini-ImageNet 少样本分类中达到与 MAML 相近的表现，并因较低更新方差而更快收敛。

**阅读价值：**提供实现简单的少样本学习基线，可借助公开实现研究任务内更新步数、梯度组合与初始化泛化之间的关系。

**证据与限制：**证据主要来自文中少样本分类基准和示例，不能保证跨任务普遍优于 MAML；单步任务更新等同于联合训练，不能据此获得文中多步更新的元学习效果。

[原文](https://openai.com/index/reptile)
