# UNREAL智能体：用无监督辅助任务加速强化学习

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-11-17

博客介绍UNREAL（UNsupervised REinforcement and Auxiliary Learning）智能体，在A3C基础上增加两个辅助任务：像素控制，学习动作如何改变屏幕画面，从而学到对游戏有用的视觉特征；奖励预测，从短历史情境预测即时奖励出现，并按等比例呈现有奖励与无奖励历史以应对稀疏奖励。在13个Labyrinth关卡上，UNREAL学习速度比此前最优A3C快10倍以上，达到专家人类表现的87%，部分关卡超过人类；在57个Atari游戏上平均达到人类表现的9倍。

### 用途

为强化学习研究者提供通过辅助任务提升学习速度和最终性能的具体方法，论文附arXiv链接，可参考其像素控制与奖励预测的设计用于智能体训练。

### 证据与限制

结果来自DeepMind自报的Atari和Labyrinth评测，限于游戏与3D仿真环境；博客未报告在其他领域的效果。

[原文](https://deepmind.google/blog/reinforcement-learning-with-unsupervised-auxiliary-tasks)
