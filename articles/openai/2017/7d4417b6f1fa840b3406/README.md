# OpenAI Baselines 发布 ACKTR 与 A2C 强化学习算法实现

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-08-18

博客介绍 OpenAI Baselines 新增两个实现：ACKTR（使用 Kronecker 因子化信赖域的 Actor-Critic）和 A2C（A3C 的同步确定性变体）。ACKTR 采用自然梯度方向更新，比 A2C 等一阶方法样本效率更高，其 KFAC 更新每次仅比标准梯度更新多约 10–25% 计算量。官方报告同步 A2C 优于其异步实现，且在单 GPU 机器上比 A3C 更具成本效益。

### 用途

可用于了解两种强化学习算法的原理对比与实现选择依据；附带的基准测试覆盖 49 个 Atari 游戏，比较 ACKTR 与 A2C、PPO、ACER 的表现，可作为选择算法时参考。

### 证据与限制

性能对比基于当时的 Atari 基准与官方报告，ACKTR 超参数仅在 Breakout 一个游戏上调优；基准结果为博客发布时数据，不代表当前版本表现。

[原文](https://openai.com/index/openai-baselines-acktr-a2c)
