---
article_id: f8c36640d772ebc3a8a7
source_content_hash: 7727ef04fc46d0430b390b9d2b84f2cc285394c21f223037934ad7d268bc424c
generated_at: '2026-11-13T07:52:11+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 9053809617a4d8
source_anchor: we derive a bias-free action-dependent baseline for variance reduction
  which fully exploits the structural form
validation: schema, Chinese text, exact source anchor, source version
---

# 利用动作依赖的因子化基线降低策略梯度方差

摘要针对策略梯度在长时程或高维动作空间中估计方差较大的问题，提出利用随机策略结构的动作依赖基线，在不额外假设 MDP 的条件下保持无偏。作者通过理论分析和数值实验讨论其收益，并报告在标准基准、手部操作及合成任务中加快学习，其中包括二维千维目标匹配之外的 2000 维目标匹配任务。该思路还可扩展到部分可观测及多智能体任务。

**阅读价值：**为高维控制中的梯度估计设计提供参考，重点是利用策略因子结构增加基线信息，同时控制估计偏差。

**证据与限制：**页面仅有摘要，未提供公式、具体策略分解条件、对照数据或加速幅度；2000 维结果来自合成任务，不能直接视为真实机器人验证。

[原文](https://openai.com/index/variance-reduction-for-policy-gradient-with-action-dependent-factorized-baselines)
