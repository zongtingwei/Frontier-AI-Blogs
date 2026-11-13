---
article_id: 5543eae6f599212338d1
source_content_hash: 146d01288c43f5511f414fe784bbb4cbd0decf530142c4a1bb368f002880c361
generated_at: '2026-11-13T07:50:17+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 1442c1ffb9df3f
source_anchor: Initial experiments show that agent competence scales with increasing
  multiagent interaction.
validation: schema, Chinese text, exact source anchor, source version
---

# Neural MMO：大规模多智能体游戏环境

文章介绍面向强化学习的 Neural MMO，支持数量可变的智能体在不重置的持久环境中觅食、取水和战斗，以存活时长作为奖励。初步实验发现，增加同时在线的智能体有助于扩大探索范围，增加独立参数种群则促进不同区域的生态位分化；通过合并不同训练服务器种群进行对抗评估，大规模设置下训练的策略表现更好。

**阅读价值：**为研究多智能体竞争、自发探索和种群分化提供环境设计与评测参考，尤其适合考察持续交互下策略如何适应其他学习者。

**证据与限制：**结论来自特定游戏规则、简单策略网络和初步实验；生态位分化依赖足够大的资源丰富环境，不能直接外推为现实生态规律或通用智能提升。

[原文](https://openai.com/index/neural-mmo)
