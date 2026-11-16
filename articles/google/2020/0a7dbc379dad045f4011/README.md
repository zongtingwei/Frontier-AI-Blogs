# MuZero技术报告：基于学习模型的规划掌握Atari、围棋、国际象棋与将棋

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/25588ee1d48690b33359a08a42fadfe86335aefefeee241d465b8bbd5eaa445c.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2020-02-21

该报告介绍DeepMind的MuZero算法，将树搜索与学习模型结合，无需环境规则或动力学知识即可规划。模型由表示函数、动力学函数和预测函数组成，在隐状态上迭代预测奖励、策略和价值函数三个量，端到端训练，隐状态无需重建观测或对应真实环境状态。评测中，MuZero在57个Atari游戏上以20B帧数据达到中位2041.1%、均值4999.2%的人类归一化分数，超越模型-free方法R2D2（中位1920.6%）；MuZero Reanalyze版本每游戏仅用200M帧达到中位731%，高于IMPALA、Rainbow和LASER。在不提供规则的围棋、国际象棋和将棋上，MuZero匹配了提供规则的AlphaZero的超人表现，围棋中甚至略超AlphaZero（每节点评估用16个残差块少于AlphaZero的20个）。消融实验显示，在Ms. Pacman中MCTS训练优于Q-learning，且即使每步仅6次模拟也能有效学习。

### 用途

了解价值等价模型如何避免传统model-based RL的模型误差累积问题；报告给出完整搜索算法（含pUCT规则与值归一化）、网络架构、超参数和TPU资源配置，可用于复现或改进MuZero类算法；Reanalyze机制是提高样本效率的具体参考方案。

### 证据与限制

结果限于棋盘游戏和Atari域；动力学函数为确定性建模，随机扩展留待后续工作；方法不直接适用于不完美信息游戏如扑克；Atari中搜索扩展性能在约100次模拟后趋于平台，模型在视觉复杂域的不准确性限制了规划收益；MuZero在Montezuma's Revenge等稀疏探索游戏中得分为0或接近0。

[原文](https://arxiv.org/pdf/1911.08265)
