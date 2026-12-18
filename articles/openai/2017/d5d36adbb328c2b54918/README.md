# OpenAI介绍进化策略（ES）作为强化学习的可扩展替代方案

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-03-24

OpenAI在博客中介绍用进化策略（ES）优化策略网络参数：每次对参数向量加高斯噪声生成约100个候选，独立评估各候选总回报，再按回报加权求和更新参数，无需反向传播。在MuJoCo和Atari基准上，ES在1440个CPU核心上10分钟训练出3D人形行走器（32核A3C约需10小时），720核1小时的Atari表现与A3C一天训练相当，但按样本数衡量数据效率最差低约10倍。ES优势包括高并行性（只需传输标量）、超参数更少、对稀疏奖励更稳健，局限在于参数加噪声必须引起行为差异才能产生梯度信号。

### 用途

帮助研究者在分布式RL场景中评估ES替代方案，博客给出核心算法的简短代码示例，并开源了GitHub入门代码库与论文（arXiv:1703.03864）供复现。

### 证据与限制

结论仅适用于需采样估计期望奖励梯度的强化学习场景；监督学习不受影响，MNIST上用ES估梯度比反向传播慢可达1000倍。数据与结果为OpenAI当时的实验报告，ES在部分MuJoCo任务上未能超过TRPO，且Montezuma's Revenge等任务上存在探索困难。

[原文](https://openai.com/index/evolution-strategies)
