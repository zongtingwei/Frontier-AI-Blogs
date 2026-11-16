# SelMo利用好奇探索涌现行为并复用技能

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-09-17

SelMo以离策略方式训练世界模型，按下一观测预测误差赋予好奇奖励，并用MPO更新策略。仅优化好奇目标时，6自由度JACO机械臂涌现抓取、移动方块等行为，20自由度OP3人形机器人涌现直立、单脚平衡和安全坐下等行为，但旧行为会被后续策略覆盖。实验随机保留五个JACO探索快照作辅助技能，使“举起红方块”的下游学习达到与人工奖励课程相近的提速。

### 用途

为无任务奖励条件下发现机器人技能，以及把探索中瞬态行为保存为分层强化学习的预训练辅助技能提供参考。

### 证据与限制

结果仅来自两个仿真连续控制领域和一个JACO下游任务；随机快照复用不等于已解决有用技能的自动识别与保留，也未证明对真实机器人或广泛任务有效。

[原文](https://deepmind.google/blog/is-curiosity-all-you-need-on-the-utility-of-emergent-behaviours-from-curious-exploration)
