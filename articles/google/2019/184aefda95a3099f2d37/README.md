# AlphaStar 通过多智能体强化学习达到《星际争霸II》宗师级

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-10-30

博客报告 AlphaStar 的后续研究：在经过职业选手认可的限制条件下（使用摄像机界面、每 5 秒最多 22 个智能体动作），在 Battle.net 官方服务器匿名排位，达到全部三个种族（Protoss、Terran、Zerg）的宗师级，排名超过 99.8% 的活跃玩家。核心技术包括 League 训练（主智能体与专门暴露其弱点的 exploiter 智能体共同训练）、模仿学习初始化策略与防止遗忘的蒸馏、以及新的 off-policy 强化学习算法。

### 用途

理解开放式学习（open-ended learning）在巨大动作空间（每时间步最多 10^26 可能动作）中的具体方法：League 机制如何解决自博弈中的“遗忘”与策略循环问题，模仿学习与潜变量如何引导探索；对多智能体强化学习研究者有方法论参考价值。

### 证据与限制

结果限于 StarCraft II 游戏环境，且在人为设定的动作频率和视角限制下取得，博客亦引述职业选手指出系统仍有可被识别的弱点；博客对该方法能否推广到真实世界领域仅表达期望，未提供实际验证。

[原文](https://deepmind.google/blog/alphastar-grandmaster-level-in-starcraft-ii-using-multi-agent-reinforcement-learning)
