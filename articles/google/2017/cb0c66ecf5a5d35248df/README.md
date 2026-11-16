# 基于种群的训练（PBT）：并行训练中动态调整超参数

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-11-27

博客介绍DeepMind的Population Based Training（PBT）方法：像随机搜索一样并行训练多个网络，但训练过程中各worker可周期性地利用种群信息（复制表现更好者的模型参数）并随机探索新超参数，从而在训练中自适应调整超参数而无需重新训练。官方报告称其在DeepMind Lab、Atari、StarCraft II强化学习任务上稳定训练并超越当时基线；用于GAN训练将CIFAR-10的Inception Score从6.45提升到6.9；用于Google机器翻译网络自动找到可匹配甚至超越人工调优 schedules 的超参数方案，且耗时相当于单次训练。

### 用途

了解一种无额外计算开销、易接入现有流程的超参数在线优化方法及其在RL、GAN、机器翻译上的具体效果数据，可用于模型训练流程设计。

### 证据与限制

效果数据来自论文与官方自报（arXiv:1711.09846），限于所测任务与对比基线；机器翻译性能'匹配或超越'为作者表述，未给出公开基准细节。

[原文](https://deepmind.google/blog/population-based-training-of-neural-networks)
