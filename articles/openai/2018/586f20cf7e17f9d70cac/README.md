# 基于预测奖励的强化学习：随机网络蒸馏

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-10-31

文章介绍随机网络蒸馏（RND），通过预测固定随机网络在当前观察状态上的输出，以预测误差奖励新颖状态，并结合游戏得分训练智能体。官方报告 Montezuma’s Revenge 大规模实验九次运行的平均回报为10000；另一组更长实验中有一次达到17500并通过第一关。文章还区分纯好奇心学习与 RND，讨论随机性干扰及实现细节对结果的影响。

### 用途

为稀疏奖励任务提供探索奖励设计参考，说明如何用确定性预测目标衡量新颖性，以及分别估计内在和外在奖励的价值。

### 证据与限制

RND 的主要游戏成绩使用了外在得分，不能视为纯无奖励学习成果；通关是部分运行中的结果，性能依赖规模、训练时长和工程细节。

[原文](https://openai.com/index/reinforcement-learning-with-prediction-based-rewards)
