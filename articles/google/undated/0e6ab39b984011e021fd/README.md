# SC2LE：DeepMind 与 Blizzard 将《星际争霸II》开放为深度强化学习研究环境的技术报告

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/59ae9aac4ba8a6243e36ca5b86bc6cb5e03d74b910bd40cf1b3cc38d97e9ddf9.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：未标注

报告介绍 DeepMind 与 Blizzard 联合发布的 SC2LE（StarCraft II Learning Environment），包含 Linux 版 StarCraft II 二进制、游戏 API 和开源 Python 接口 PySC2。观测以屏幕和小地图特征层（实验中分辨率为 64×64）及非空间特征给出，动作空间模仿人类点选界面，约 300 个动作函数加 13 类参数，组合空间约 10^8；智能体每 8 游戏帧执行一次动作（约 180 APM）。环境附 7 个迷你游戏（如 MoveToBeacon、CollectMineralShards、BuildMarines）和来自 BattleNet 天梯的约 80 万局人类回放数据。基线方面，使用 A3C 训练 Atari-net、FullyConv 和 FullyConv LSTM 三种架构：在迷你游戏上达到接近新手水平，部分任务胜过 DeepMind 内部测试者但仍全面落后于 GrandMaster 玩家；在完整 1v1 对局（Terran 对 Terran，Abyssal Reef LE 地图）上，无论使用胜负奖励还是 Blizzard 分数奖励，基线智能体均无法战胜最简单的内置 AI。监督学习方面，用 80 万局回放训练双头网络：FullyConv 架构预测胜负的准确率达 64%，15 分钟后可达 65%；动作预测的 top-1 准确率约 37.8-37.9%，arFullyConv 在屏幕坐标预测上更优（10.5% 对 9.5%），模仿学习策略在受限的 BuildMarines 迷你游戏上超过了报告中的 RL 基线。

### 用途

可了解 SC2LE 环境的观测、动作与奖励设计细节，以及当时深度 RL 基线在该域的具体表现和失败模式；报告中关于特征层分辨率、APM 设置、奖励结构（胜负/Blizzard 分数）与迷你游戏定义的内容，可作为构建复杂 RL 实验环境或设计模仿学习加强化学习混合流程的参考。

### 证据与限制

结果基于 2017 年报告发布时的基线算法（A3C）和简化设置：观测为预处理特征层而非 RGB 像素、动作经抽象化、以回合制 lock-step 运行而非实时，且完整对局仅限对战内置 AI；报告明确指出未来版本可能放宽这些简化。迷你游戏成绩与人类对比仅基于两名人类基线（一名新手、一名 GrandMaster），回放数据非精英过滤（Master 级不足 1%），全部数值仅反映当时实验条件，不代表后续系统（如 AlphaStar）的性能。

[原文](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/deepMind-and-blizzard-open-starcraft-ii-as-an-ai-research-environment/sc2le.pdf)
