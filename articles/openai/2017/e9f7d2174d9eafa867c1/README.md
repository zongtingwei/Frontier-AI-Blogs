# OpenAI Baselines 开源 DQN 及三个变体与强化学习实现最佳实践

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-05-24

博客介绍 OpenAI 开源的 Baselines 项目，首批发布 DQN 及 Double Q Learning、Prioritized Replay、Dueling DQN 三个变体，性能与已发表结果相当。文中给出实现最佳实践：与随机动作基线对比、警惕不报错的隐蔽 bug（抽样十个热门复现中六个被发现有 bug）、用 Gym 的 play 函数以智能体视角检查观察、先修 bug 再调超参数（epsilon 在前 100 万步降到 0.1、随后 2400 万步降到 0.01）、核对论文中误差裁剪的两种解读对应 Huber Loss。

### 用途

帮助强化学习研究者避免复现中的隐蔽错误，直接使用已验证的 DQN 实现和训练好的智能体，并参考 iPython notebook 中的 Atari 游戏性能基准比较各变体表现。

### 证据与限制

发布时间为博客当时的计划，算法按月陆续发布；性能基准仅限 Atari 游戏场景；bug 样本来自十个热门复现的抽查，非全面统计。

[原文](https://openai.com/index/openai-baselines-dqn)
