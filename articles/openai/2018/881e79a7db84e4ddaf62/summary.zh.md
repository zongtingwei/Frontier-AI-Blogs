---
article_id: 881e79a7db84e4ddaf62
source_content_hash: 27d75c02393df7daeabd70acc45b63beac676405eb4056ec340a937b74b30bed
generated_at: '2026-11-13T07:52:11+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 9053809617a4d8
source_anchor: OpenAI Five plays 180 years worth of games against itself every day,
  learning via self-play.
validation: schema, Chinese text, exact source anchor, source version
---

# OpenAI Five：通过自我对弈学习团队竞技

文章介绍由五个神经网络组成的 OpenAI Five：它通过大规模 PPO 自我对弈训练，不使用人类对局数据，并在受限规则下击败业余队伍、赢下部分半职业队训练赛。系统为每个英雄配置独立 LSTM，通过奖励设计、训练随机化及逐步提高团队奖励权重，学会协作和长期策略。当时挑战顶尖职业队仍是目标，文中尚未报告该目标实现。

**阅读价值：**为研究长时程强化学习、多智能体协作及分布式训练提供具体案例，也展示了历史对手采样和环境随机化如何辅助探索。

**证据与限制：**结果来自受限英雄与游戏机制下的比赛；出装、技能升级和信使管理仍含脚本。系统直接读取游戏状态且反应快于人类，尚不能据此证明完整职业赛能力或现实任务泛化。

[原文](https://openai.com/index/openai-five)
