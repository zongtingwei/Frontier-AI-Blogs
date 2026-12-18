# OpenAI 发布八个机器人研究仿真环境与 Hindsight Experience Replay 实现

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-02-26

博客介绍 OpenAI 开源了八个基于 MuJoCo 和 Gym 的机器人仿真环境（四个基于 Fetch 平台、四个基于 ShadowHand），并附 Baselines 版 Hindsight Experience Replay（HER）实现，均来自其过去一年的研究，用于训练可在实体机器人上工作的模型。环境默认使用稀疏奖励（未达成目标为 -1，达成后为 0），每环境另含稠密奖励版本。实验显示，DDPG + HER 在稀疏奖励下显著优于其他配置，在该任务上成功学到策略，而纯 DDPG 基本无法学习。

### 用途

可在 Gym 中直接使用这些比旧有 MuJoCo 连续控制环境更难的目标导向操作任务；博客还列出九项改进 HER 的研究方向（如自动事后目标选择、无偏 HER、HER 与 HRL 或 on-policy 算法结合），可作研究选题参考，并说明 goal 环境对 Gym API 的兼容性改动与代码用法。

### 证据与限制

文中结果为仿真环境中的评测；官方称已用这些环境训练出能在实体机器人上工作的模型，但博客未给出具体实体机器人数据。结论基于 DDPG+HER 对比实验，适用于该发布的任务集合，不必然推广到其他 RL 场景。

[原文](https://openai.com/index/ingredients-for-robotics-research)
