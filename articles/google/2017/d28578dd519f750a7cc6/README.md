# FuN：分层强化学习的封建网络架构技术报告

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/edba899be9381aaba69f71467e83fe64aac5bc4a61a779a8ecbaafa270c60e48.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2017-03-06

报告介绍 FeUdal Networks（FuN），一种受 Dayan & Hinton（1993）封建强化学习启发的两层分层强化学习架构：Manager 在低时间分辨率上于潜空间设定方向性目标，Worker 在每个环境时间步生成原始动作，并通过内在奖励被激励跟随目标；Manager 与 Worker 之间不传播梯度，Manager 由环境奖励独立训练，使用近似 transition policy gradient 更新和新型 dilated LSTM（实验中 r=10，预测视野 c=10）。实验用 A3C 优化，在 ATARI 游戏和 DeepMind Lab 3D 记忆任务上进行，基线为 CNN+LSTM 智能体。关键结果包括：在稀疏奖励的 Montezuma's Revenge 上 FuN 不到 200 个 epoch 即解决第一房间并最终得分最高达 2600 分，而 LSTM 基线超过 300 个 epoch 才达 400 分并停滞至约 900 个 epoch；在 Ms. Pacman、Amidar、Gravitar 等需长期信用分配的游戏上 FuN 显著优于基线，但对 Option-Critic 的比较显示 Seaquest 得分相近、Ms. Pacman 翻倍、Zaxxon 三倍以上、Asterix 超过 20 倍；在 water maze、T-maze、non-match 等记忆任务上 FuN 一致快于并高于 LSTM。消融实验确认 transition policy gradient、方向性目标（而非绝对目标）、Manager 低时间分辨率和内在奖励均为关键设计。

### 用途

可用于了解分层强化学习中目标设定与目标达成的解耦设计、方向性潜目标与 transition policy gradient 的具体数学形式，以及 dilated LSTM 支持长序列 BPTT（FuN 用 400，而 LSTM 用 100 会损害性能）的实现方式；报告的消融分析和超参数设置（学习率、折扣因子、BPTT 长度等）可为复现或设计类似分层 RL 智能体提供参考，其中的转移实验还展示了 Manager transition policy 在不同 action repeat 设置间的可迁移性。

### 证据与限制

结果限于报告测试的 ATARI 游戏子集和 4 个 DeepMind Lab 记忆任务，并非全基准；在 Seaquest、Breakout 和 Alien 等游戏上 LSTM 基线更优或表现相当，报告承认这些游戏中长期信用分配不关键；与 Option-Critic 的比较使用了原论文报告的分数而非统一重跑；dLSTM 单独作为智能体使用时通常劣于 LSTM 和完整 FuN；纯架构与训练细节针对当时 A3C 框架，跨环境泛化未系统验证。

[原文](https://arxiv.org/pdf/1703.01161)
