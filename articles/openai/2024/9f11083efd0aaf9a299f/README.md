# 改进一致性模型的训练技术

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-06-20

文章研究无需蒸馏、直接从数据学习的一致性训练，通过移除教师一致性模型的指数移动平均、采用 Pseudo-Huber 损失、对数正态噪声调度及逐步加倍离散步数等改进提升质量。作者报告在 CIFAR-10 和 ImageNet 64×64 上，单步采样 FID 为2.51和3.25，两步为2.24和2.77，并在所述比较中超过蒸馏方法。

### 用途

为复现和改进一致性训练提供具体技术线索，尤其适合研究教师更新、损失函数和噪声调度对少步生成质量的影响。

### 证据与限制

结果来自作者报告的图像基准实验；所给概述未提供各项改动的独立贡献、完整超参数或计算成本，不能据此判断普遍优势。

[原文](https://openai.com/index/improved-techniques-for-training-consistency-models)
