---
article_id: 7d4417b6f1fa840b3406
source_content_hash: 0f07d28e462d2c707ac7a41b9d01fde343d1d4437dbaf163d9ea1b2458883f9e
generated_at: '2026-11-13T07:52:24+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 6c4ae0a508125d
source_anchor: ACKTR is a more sample-efficient reinforcement learning algorithm than
  TRPO and A2C
validation: schema, Chinese text, exact source anchor, source version
---

# OpenAI Baselines：ACKTR 与 A2C 实现

文章介绍当时发布的 ACKTR 与 A2C：ACKTR 结合 actor-critic、信赖域优化及 Kronecker 分解，以近似自然梯度改善样本效率，官方报告其每次更新比标准梯度更新多约 10% 至 25% 的计算开销。A2C 采用同步方式汇总多个执行者的经验，便于利用 GPU 大批量计算。文章提供 Atari 等任务的比较，并报告其同步 A2C 实现优于自家的异步实现。

**阅读价值：**有助于区分环境交互成本和单次更新计算成本，并据此比较自然梯度方法与同步 actor-critic 的工程取舍。

**证据与限制：**结论依赖文中实现、硬件与基准；49 款 Atari 游戏的 ACKTR 超参数仅在 Breakout 上调整，不能据此认定其在所有任务中占优。

[原文](https://openai.com/index/openai-baselines-acktr-a2c)
