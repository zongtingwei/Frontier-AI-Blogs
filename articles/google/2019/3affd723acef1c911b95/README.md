# AlphaStar：以联赛训练挑战《星际争霸 II》

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-01-24

博客报告 AlphaStar 于 12 月 19 日在职业比赛条件下以 5–0 战胜 MaNa，此前也以 5–0 战胜 TLO；系统直接从原始游戏数据经监督学习和强化学习训练。其网络结合 Transformer、深层 LSTM、自回归策略头和指针网络，并通过不断分支竞争者、调整学习目标的联赛式多智能体训练探索策略；联赛运行 14 天，每个智能体使用 16 个 TPU，最多经历 200 年实时对局。原始接口版本平均约 280 APM、观察至行动平均延迟 350 毫秒，最终策略组合可在单块桌面 GPU 上运行。

### 用途

为不完全信息、长时序和大动作空间问题提供多智能体联赛训练实例，并展示如何结合模仿学习、离策略 actor-critic、经验回放、自模仿和策略蒸馏；对天气、语言及安全鲁棒性的延伸仅属研究启示。

### 证据与限制

评测限于 Protoss 对 Protoss、CatalystLE 地图和游戏 v4.6.2，不能外推为所有种族或现实任务能力。比赛版可直接读取可见单位而无需移动镜头；仅训练 7 天的镜头接口原型在表演赛中负于 MaNa。完整技术论文当时仍在准备， superiority 归因主要是团队对实验的分析。

[原文](https://deepmind.google/blog/alphastar-mastering-the-real-time-strategy-game-starcraft-ii)
