# 通过学习深度逆动力学模型实现仿真到现实迁移

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-10-11

文章研究仿真策略的状态轨迹在现实中仍合理、但具体控制动作因摩擦、接触、质量或几何差异而失效的情况。方法先计算仿真策略预期到达的后续状态，再由学习得到的深度逆动力学模型选择实现这些状态的现实动作，并配套增量数据采集方案；官方报告，其实验表现优于包括输出误差控制和高斯动力学适配在内的多种基线。

### 用途

为保留仿真策略的状态目标、单独适配现实控制动作提供方法参考，也强调了逆动力学模型的数据采集环节。

### 证据与限制

适用前提是仿真中的状态序列在现实中仍然合理；摘要未交代机器人类型、实验规模或提升幅度，模型效果也受训练数据限制。

[原文](https://openai.com/index/transfer-from-simulation-to-real-world-through-learning-deep-inverse-dynamics-model)
