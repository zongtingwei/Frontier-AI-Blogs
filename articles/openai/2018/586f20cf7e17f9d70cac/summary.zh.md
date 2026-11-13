---
article_id: 586f20cf7e17f9d70cac
source_content_hash: 030f54911cf09ce28d33d555bdb0ec82507d82a81bff51bf8a957a640132d121
generated_at: '2026-11-13T07:50:17+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 1442c1ffb9df3f
source_anchor: In unfamiliar states it’s hard to guess the output, and hence the reward
  is high.
validation: schema, Chinese text, exact source anchor, source version
---

# 基于预测奖励的强化学习：随机网络蒸馏

文章介绍随机网络蒸馏（RND），通过预测固定随机网络在当前观察状态上的输出，以预测误差奖励新颖状态，并结合游戏得分训练智能体。官方报告 Montezuma’s Revenge 大规模实验九次运行的平均回报为10000；另一组更长实验中有一次达到17500并通过第一关。文章还区分纯好奇心学习与 RND，讨论随机性干扰及实现细节对结果的影响。

**阅读价值：**为稀疏奖励任务提供探索奖励设计参考，说明如何用确定性预测目标衡量新颖性，以及分别估计内在和外在奖励的价值。

**证据与限制：**RND 的主要游戏成绩使用了外在得分，不能视为纯无奖励学习成果；通关是部分运行中的结果，性能依赖规模、训练时长和工程细节。

[原文](https://openai.com/index/reinforcement-learning-with-prediction-based-rewards)
