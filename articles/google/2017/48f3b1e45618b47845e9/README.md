# 超越平均奖励的分布式强化学习

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-07-24

博客介绍将强化学习从预测平均奖励改为建模完整价值分布的方法，并用分布式Bellman方程分别保留不同结果。研究者在DQN中把单一输出改为51个可能值并更换学习规则，报告其用25%的训练时间达到已训练DQN的75%性能，且大幅超过可比方法。Atari实验还显示，分布可呈现部分可观测性和智能体自身行为造成的不确定性。

### 用途

为区分安全与风险选择、拆解随机性来源，以及设计辅助预测和分布式价值学习提供具体方法与实验参照。

### 证据与限制

结果来自论文中的Atari 2600等实验，作者也指出方法仍处早期；不能据此推断所有环境或实际任务都会获得同等收益。

[原文](https://deepmind.google/blog/going-beyond-average-for-reinforcement-learning)
