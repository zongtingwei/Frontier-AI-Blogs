# 强化学习的分布视角：Categorical DQN（C51）技术报告

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/a176a82385802ed7c7073eb9634fe01741da5789bd58063f8274033524e48524.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2017-07-21

报告提出以随机回报Z的完整分布（value distribution）而非其期望Q作为强化学习的核心建模对象，给出分布式Bellman方程，并证明固定策略下的分布Bellman算子在最大形式Wasserstein度量d̄p下是γ-压缩，而在总变差、KL散度、Kolmogorov距离下均不是；控制设定下的最优性算子则不是任何分布度量下的压缩，仅能弱收敛到非平稳最优值分布集合。算法上，报告用N个原子（VMIN、VMAX为界，取VMAX=−VMIN=10，N=51）的离散分布参数化价值分布，提出将样本Bellman更新投影到原子支撑上的categorical算法，以交叉熵（KL）损失训练，构成Categorical DQN（C51）。在Arcade Learning Environment的57个Atari 2600游戏上评测（DQN架构、Adam优化、训练约2亿帧），C51在多数游戏上超过DQN、Double DQN、Dueling、Prioritized Replay等基线：人归一化均值701%、中位数178%（勘误后数值），超40个游戏的人基准；50百万帧内在45/57个游戏超过训练完成的DQN；在随机执行（p=0.25拒绝动作）设定下均值/中位数分别提升126%/21.5%。报告还用CliffWalk的10000条Monte-Carlo轨迹验证categorical投影确实最小化Wasserstein距离，而直接以随机梯度最小化Wasserstein损失会陷入局部最优。

### 用途

可作为分布强化学习的奠基性理论与算法参考：理解分布式Bellman算子的收敛性边界（策略评估可压缩、控制设定不压缩），以及categorical投影更新的具体实现（Algorithm 1）；其Atari逐游戏分数表（Figure 14）可用于对比后续算法基线；报告关于稀疏奖励、状态混叠、内在随机性等“为何学分布有效”的讨论可为算法设计提供思路。

### 证据与限制

理论与实证结果限于离散动作、折扣回报的MDP设定及Atari/ALE基准，未验证连续控制等其他领域；控制设定的收敛仅为到非平稳最优值分布集合的弱/点态收敛，且Atari分数为该报告当时的评测结果，UNREAL因异步设定与逐游戏调参被作者注明不完全可比；勘误指出均值分数曾误报为1010%，更正为701%（源于Atlantis超30分钟评测集，30分钟上限下该游戏为841,075分）；未提供Atari之外的复现或下游应用证据。

[原文](https://arxiv.org/pdf/1707.06887)
