---
article_id: 581dd87d0e73fa146e82
source_content_hash: 919c742047c0895b8119e64f7b31990f091e06ce51e18102bad179700a105588
generated_at: '2026-11-13T07:52:24+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 6c4ae0a508125d
source_anchor: We dealt with this by pitting each agent against several different
  opponents rather than just one.
validation: schema, Chinese text, exact source anchor, source version
---

# 竞争性自博弈

文章介绍在模拟三维机器人比赛中通过自博弈学习复杂动作，各智能体独立使用 PPO，训练奖励从辅助站立、移动逐渐转为比赛胜负。研究观察到扑抢、闪躲、假动作和踢接球等行为，并展示相扑策略迁移到未见过的风力扰动环境后保持站立。为缓解针对单一对手的过拟合，训练加入并行策略与历史策略组成的多样化对手集合。

**阅读价值：**可参考其用竞争产生训练难度、逐步撤除辅助奖励及混合历史对手的做法，设计多智能体技能学习实验。

**证据与限制：**证据主要来自特定模拟比赛与单项迁移示例；复杂行为涌现不等于通用物理能力，也未保证面对任意新对手都能泛化。

[原文](https://openai.com/index/competitive-self-play)
