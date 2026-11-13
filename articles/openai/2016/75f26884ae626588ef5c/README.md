# 生成对抗网络、逆强化学习与能量模型之间的联系

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-11-11

文章从学习代价函数的共同机制出发，说明某些逆强化学习方法与生成对抗网络在数学上等价：具体对应最大熵逆强化学习的采样算法，以及将可计算的生成器密度作为判别器额外输入的 GAN。由于最大熵逆强化学习也是能量模型的特例，作者进一步讨论将 GAN 视为训练能量模型的算法，希望促进三个领域的方法交流。

### 用途

为比较生成建模与模仿学习的训练目标提供理论视角，可作为探索更稳定、可扩展算法的研究参考。

### 证据与限制

等价性针对特定算法及生成器密度可计算等条件，不能推广为所有 GAN 与逆强化学习方法均等价；摘要未提供稳定性或扩展性提升的实验结果。

[原文](https://openai.com/index/a-connection-between-generative-adversarial-networks-inverse-reinforcement-learning-and-energy-based-models)
