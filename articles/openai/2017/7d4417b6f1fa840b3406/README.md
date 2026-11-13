# OpenAI Baselines：ACKTR 与 A2C 实现

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-08-18

文章介绍当时发布的 ACKTR 与 A2C：ACKTR 结合 actor-critic、信赖域优化及 Kronecker 分解，以近似自然梯度改善样本效率，官方报告其每次更新比标准梯度更新多约 10% 至 25% 的计算开销。A2C 采用同步方式汇总多个执行者的经验，便于利用 GPU 大批量计算。文章提供 Atari 等任务的比较，并报告其同步 A2C 实现优于自家的异步实现。

### 用途

有助于区分环境交互成本和单次更新计算成本，并据此比较自然梯度方法与同步 actor-critic 的工程取舍。

### 证据与限制

结论依赖文中实现、硬件与基准；49 款 Atari 游戏的 ACKTR 超参数仅在 Breakout 上调整，不能据此认定其在所有任务中占优。

[原文](https://openai.com/index/openai-baselines-acktr-a2c)
