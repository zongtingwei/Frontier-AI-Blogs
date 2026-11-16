# Perceiver 与 Perceiver IO：处理多种数据的通用架构

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-08-03

博客介绍 DeepMind 在 ICML 2021 发表的 Perceiver 及其后续 Perceiver IO。该架构基于 Transformer 注意力机制，先将输入编码进小型 latent array，使计算代价与输入规模解耦，从而处理图像、点云、音频、视频等大规模数据；Perceiver IO 进一步用注意力从 latent array 解码，支持多种输出，可用于语言、视觉、多模态与 StarCraft II 等任务，并在光流估计上达到当时最先进水平。

### 用途

说明通用注意力架构如何绕开标准 Transformer 对输入规模的限制，代码已在 GitHub 开源，可供研究者复用于多类型输入输出任务。

### 证据与限制

性能结论来自博客发布时的论文与基准测试；图 3 的光流结果为官方展示，具体基准数字需查阅原论文。

[原文](https://deepmind.google/blog/building-architectures-that-can-handle-the-worlds-data)
