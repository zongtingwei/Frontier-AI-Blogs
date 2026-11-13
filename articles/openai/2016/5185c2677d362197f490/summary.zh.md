---
article_id: 5185c2677d362197f490
source_content_hash: 52ae0478496d93c6ebd65835626bca96e7dee7d2214b90368163aec492bd1dbb
generated_at: '2026-11-13T07:54:29+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2e8e01345af147
source_anchor: States are mapped to hash codes, which allows to count their occurrences
  with a hash table.
validation: schema, Chinese text, exact source anchor, source version
---

# #Exploration：深度强化学习中的计数探索研究

研究摘要提出把高维或连续状态映射为哈希码，再统计访问次数并据此计算探索奖励，使经典计数探索可用于深度强化学习。作者报告，简单哈希已能在多个困难任务中获得良好表现，领域相关的学习式哈希还可进一步改善结果；分析强调哈希粒度和任务相关信息的重要性，并称方法在连续控制与 Atari 上接近当时领先水平。

**阅读价值：**为高维环境中的探索提供结构简单的基线思路，也指出设计状态聚合表示时需要关注哪些因素。

**证据与限制：**摘要未给出具体哈希实现、比较分数或统计信息；结果依赖状态映射质量，不能直接继承小型离散 MDP 中计数方法的近最优保证。

[原文](https://openai.com/index/exploration)
