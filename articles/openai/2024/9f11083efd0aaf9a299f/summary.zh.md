---
article_id: 9f11083efd0aaf9a299f
source_content_hash: 5c3c72c7438af4cf91e42f927bb288651e34bdd31cf252ad2f01c0ed148840d1
generated_at: '2026-11-13T08:31:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ecbbfb1370fad1
source_anchor: we address by eliminating Exponential Moving Average from the teacher
  consistency model.
validation: schema, Chinese text, exact source anchor, source version
---

# 改进一致性模型的训练技术

文章研究无需蒸馏、直接从数据学习的一致性训练，通过移除教师一致性模型的指数移动平均、采用 Pseudo-Huber 损失、对数正态噪声调度及逐步加倍离散步数等改进提升质量。作者报告在 CIFAR-10 和 ImageNet 64×64 上，单步采样 FID 为2.51和3.25，两步为2.24和2.77，并在所述比较中超过蒸馏方法。

**阅读价值：**为复现和改进一致性训练提供具体技术线索，尤其适合研究教师更新、损失函数和噪声调度对少步生成质量的影响。

**证据与限制：**结果来自作者报告的图像基准实验；所给概述未提供各项改动的独立贡献、完整超参数或计算成本，不能据此判断普遍优势。

[原文](https://openai.com/index/improved-techniques-for-training-consistency-models)
