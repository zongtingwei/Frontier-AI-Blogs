---
article_id: acd6abaea30b308f49a4
source_content_hash: 7e8033eb410b910d8b0e64787bdb1cd095837c2e286cd1f6672673c9090e3427
generated_at: '2026-11-13T07:52:11+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 9053809617a4d8
source_anchor: Instead, our contest tests an algorithm on previously unseen video
  game levels.
validation: schema, Chinese text, exact source anchor, source version
---

# Retro 竞赛：在未见游戏关卡上评测迁移学习

文章介绍当时启动的 Retro 迁移学习竞赛，以 Sonic 训练关卡和未见定制测试关卡，评估强化学习从既往经验中快速学习的能力。每个测试关卡提供约一百万时间步、十八小时游戏交互预算；官方报告预训练后微调让 PPO 得分接近翻倍，但仍明显落后于人类。配套发布内容包括 Gym Retro 初版、算法基线和人类通关记录。

**阅读价值：**提供区分训练环境记忆与新任务适应的评测思路，并为迁移学习、示范学习和探索研究提供实验资源参考。

**证据与限制：**主要考察同一游戏系列内的关卡迁移，不能直接代表跨游戏或现实任务泛化；刷分和穿墙等漏洞行为也说明奖励得分不必然对应正常通关。

[原文](https://openai.com/index/retro-contest)
