# Roboschool：开源机器人仿真环境，与 OpenAI Gym 集成

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-05-15

博客介绍 Roboschool，一款与 OpenAI Gym 集成的开源机器人仿真软件，基于 Bullet 物理引擎，免去 MuJoCo 付费许可限制。当时共提供十二个环境，其中八个是 MuJoCo 环境的免费替代版本并被调整得更真实，另含更难的 Humanoid 变体（HumanoidFlagrun、HumanoidFlagrunHarder）和多玩家 Pong。它还支持在同一环境中训练多个智能体，并附有已训练策略的 agent_zoo 文件夹和 demo_race 脚本。

### 用途

读者可在无付费许可的条件下复现和扩展 Gym 中的机器人控制实验，使用官方提供的已训练策略与竞速演示脚本，并参考多智能体对抗训练中策略相互震荡的问题分析。

### 证据与限制

内容基于发布时（官方报告）的产品状态；部分实验性环境（如多人 Pong）的同步训练效果不佳，训练数小时后双方策略均未学到有用内容。

[原文](https://openai.com/index/roboschool)
