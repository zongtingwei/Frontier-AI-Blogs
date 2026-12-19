# 大型神经网络训练的并行与省内存技术概述

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-06-09

OpenAI官方博客介绍训练大模型时在多GPU上并行化的主要方法：数据并行将同一参数复制到多个GPU并处理不同数据子集，各worker平均梯度后同步更新；流水线并行按层分块到不同GPU，用microbatch减少空闲气泡；张量并行将矩阵乘法按行或列切分，并提到Megatron-LM、PTD-P和sequence parallelism等例子。博客还介绍Mixture-of-Experts用门控机制只激活部分权重，并列举Checkpointing、混合精度训练、Offloading（如ZeRO）、内存高效优化器（Adafactor）和压缩（如Gist）等省内存策略。

### 用途

帮助机器学习工程师系统理解数据并行、流水线并行、张量并行、MoE四类并行策略的原理、代价与代表实现（GPipe、PipeDream、Megatron-LM、GShard、Switch Transformer），以及降低显存占用的具体手段，可用于设计大规模分布式训练方案或面试准备。

### 证据与限制

博客为概念性科普，假设使用GPU训练但称思路适用于其他加速器；未给出具体性能数据或代码实现，提到异步同步方案会损害学习效率、实践中一般采用同步方法，仅为概述性建议。文末附OpenAI招聘信息。

[原文](https://openai.com/index/techniques-for-training-large-neural-networks)
