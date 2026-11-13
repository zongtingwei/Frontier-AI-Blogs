---
article_id: e0cf1cef88098e6b56a0
source_content_hash: 9e70d50bb52208197b38e5a802de33e93c7a33db57a86ed42a7892e5802f8010
generated_at: '2026-11-13T07:54:21+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 967947ca397350
source_anchor: the sequence of states traversed in simulation remains reasonable for
  the real world
validation: schema, Chinese text, exact source anchor, source version
---

# 通过学习深度逆动力学模型实现仿真到现实迁移

文章研究仿真策略的状态轨迹在现实中仍合理、但具体控制动作因摩擦、接触、质量或几何差异而失效的情况。方法先计算仿真策略预期到达的后续状态，再由学习得到的深度逆动力学模型选择实现这些状态的现实动作，并配套增量数据采集方案；官方报告，其实验表现优于包括输出误差控制和高斯动力学适配在内的多种基线。

**阅读价值：**为保留仿真策略的状态目标、单独适配现实控制动作提供方法参考，也强调了逆动力学模型的数据采集环节。

**证据与限制：**适用前提是仿真中的状态序列在现实中仍然合理；摘要未交代机器人类型、实验规模或提升幅度，模型效果也受训练数据限制。

[原文](https://openai.com/index/transfer-from-simulation-to-real-world-through-learning-deep-inverse-dynamics-model)
