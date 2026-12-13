# Evolved Policy Gradients：用进化策略元学习可微损失函数的强化学习方法技术报告

[OpenAI 报告目录](../../../../indexes/zh/openai/reports.md) · [原始 PDF](files/4cd39c0dea34be4771024b78a7765ff4a6796273878092e85fcf4bb1ffad0018.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2018-04-29

该报告提出 EP G（Evolved Policy Gradients）方法：用进化策略（ES）作为外环优化器，进化一个由时间卷积构成的、以智能体历史为输入的可微损失函数；内环中智能体通过随机梯度下降最小化该损失来训练策略，目标是使训练后的策略在任务分布上获得高回报。报告作者为 Rein Houthooft、Richard Y. Chen 等，来自 OpenAI、UC Berkeley 和 MIT。在 MuJoCo 随机化连续控制环境（RandomHopper、RandomWalker、RandomReacher、DirectionalHopper、GoalAnt、Fetch 等，随机化重力、摩擦、质量、连杆长度或目标位置）上，EPG 测试时学习速度快于经调优的 PPO，且测试时无需观测奖励信号（因训练中奖励已用于 ES 目标）；学习到的损失能训练出探索性行为，并自适应缩放梯度更新幅度。与 MAML 和 RL2 对比显示，EPG 的损失在分布外任务（如 GoalAnt 目标从正 x 轴泛化到负 x 轴）上优于 RL2 和 MAML，后者出现对训练任务分布的过拟合；但在分布内任务上 RL2 速度更快。报告还考察了联合进化策略初始化（EPG+I）及向更长训练步数、不同策略架构迁移的效果。

### 用途

了解如何用黑盒进化优化元学习强化学习损失函数，以及学得的损失与 MAML、RL2 等策略级元学习方法在速度、探索和分布外泛化上的差异；实现代码当时发布于 github.com/openai/EPG，可复现报告中的 MuJoCo 随机化环境实验设置。

### 证据与限制

结果限于报告测试的随机化 MuJoCo 连续控制环境，每任务需单独元训练，学得的损失对相差很大的任务（报告举例如 playing Space Invaders）未必有效；计算代价极高，例如 RandomReacher 实验中每个内环 worker 约需 196 million 步；EPG 以性能换通用性，标准 RL 损失反而更具跨任务通用性。

[原文](https://arxiv.org/pdf/1802.04821)
