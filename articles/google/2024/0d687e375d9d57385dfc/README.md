# AlphaQubit：用神经网络解码量子错误

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-11-20

博客介绍 AlphaQubit，一种基于 Transformer 的量子错误解码器，利用一致性检查预测逻辑量子比特是否发生翻转。它先用量子模拟器生成数亿示例，再用 Sycamore 实验样本微调；在新的 Sycamore 数据上，错误数比张量网络方法少 6%，比相关匹配少 30%，并在模拟的更大系统中保持优势。

### 用途

可作为量子纠错解码研究的机器学习方案，用于比较不同解码器在准确性、规模扩展和泛化方面的表现。

### 证据与限制

AlphaQubit 仍不足以在超导处理器上实时纠错；训练更高效、扩大到数百万量子比特以及实际硬件部署仍有速度和数据效率挑战。文中部分扩展结果来自模拟系统，不能等同于商业量子计算性能。

[原文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/alphaqubit-quantum-error-correction)
