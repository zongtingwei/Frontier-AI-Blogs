# LOLA算法：让强化学习智能体建模其他智能体的学习过程

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-09-14

OpenAI与牛津大学合作推出LOLA（Learning with Opponent-Learning Awareness）算法，使强化学习智能体在更新自身策略时考虑其他智能体的学习。LOLA智能体通过对方预期的学习步骤进行微分，调整自身策略以塑造对方学习方向，使其有利于自己的回报。在迭代囚徒困境和coin game中，LOLA智能体发现了自利但有合作性的策略（如tit-for-tat、主要拾取自己颜色的硬币），而Independent PPO等方法无法学到这些策略。算法支持直接访问对方策略的LOLA和从轨迹估计对手参数的LOLA-OM两种形式。

### 用途

可用于理解多智能体强化学习中对手建模的实现方法：如何通过微分对方预期策略梯度更新来塑造其他智能体的学习，以及如何用策略梯度定理以采样估计二阶项，从而适配深度强化学习设置。对研究多智能体博弈中的合作策略（如迭代囚徒困境、coin game）有直接参考意义。

### 证据与限制

LOLA依赖大batch size和完整roll-out做方差缩减，内存和计算开销大；在对手建模（LOLA-OM）下可能出现不稳定，博客称希望未来改进。结果来自游戏环境实验，未涉及真实世界场景；直接应用LOLA需要能访问其他智能体策略，LOLA-OM则只能从观测轨迹估计对手参数。

[原文](https://openai.com/index/learning-to-model-other-minds)
