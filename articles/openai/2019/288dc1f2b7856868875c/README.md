# Sparse Transformer：稀疏注意力建模长序列

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-04-23

博客介绍 Sparse Transformer，通过把 O(N²) 的自注意力改为 O(N√N) 的稀疏注意力，并用反向传播时从检查点重算注意力矩阵以降低显存，可建模此前难以处理的长序列。模型在 CIFAR-10（2.80 bits/dim）、Enwik8（0.99 bits/byte）和 ImageNet 64x64（3.44 bits/dim）上当时取得领先的密度估计成绩，可生成图像补全、无条件图像样本及约 5 秒（65,000 长度）的原始古典音乐音频。作者同时开源了在 GPU 上高效执行分块稀疏操作的 block-sparse kernels 及示例代码。

### 用途

可了解稀疏注意力（strided 与 fixed 两种二维分解模式）和检查点重算降低显存的具体做法；附开源 GPU kernels 代码仓库，便于复现实验或在自己的长序列建模任务中应用稀疏注意力；基准对比表可用于评估当时的密度建模方法。

### 证据与限制

成绩为博客发布时的基准报告，属当时的技术记录；模型用最大似然目标训练，未调温采样可能生成不真实的样本；博客指出 autoregressive 生成对很高分辨率图像或视频仍不实用，稀疏模式只是初步探索。

[原文](https://openai.com/index/sparse-transformer)
