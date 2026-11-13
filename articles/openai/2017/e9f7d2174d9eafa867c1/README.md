# OpenAI Baselines：DQN 实现与复现经验

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-05-24

文章介绍当时开源的 OpenAI Baselines，首批包含 DQN 及 Double Q Learning、Prioritized Replay、Dueling DQN 三种变体，旨在提供与已发表结果相当的可靠实现。作者结合 Atari 调试案例，强调比较随机策略、检查预处理后观察、先修复错误再调超参数，以及核对论文表述与实际梯度，避免把有缺陷的基线误当成算法进步。

### 用途

可用于制定强化学习复现和代码审查流程，尤其适合排查不报错却影响结果的预处理、梯度和探索率设置问题。

### 证据与限制

这是历史版本的发布与经验总结，文中抽查十个实现的结果不能代表所有项目；所给文本未包含完整运行命令及数值评测表。

[原文](https://openai.com/index/openai-baselines-dqn)
