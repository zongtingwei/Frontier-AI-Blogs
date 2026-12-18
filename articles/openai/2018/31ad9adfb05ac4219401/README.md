# Gym Retro：用于强化学习研究的游戏平台

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-05-25

博客介绍 Gym Retro 完整版，将公开游戏数量从约 70 个 Atari 游戏和 30 个 Sega 游戏扩展到 1000 余个，覆盖 Sega Genesis、Sega Master System、NES、SNES、Game Boy 等模拟器，并发布用于接入新游戏的集成工具。平台支持在概念相似但外观不同的游戏之间研究泛化能力。博客还报告了智能体刷分而非完成隐含任务的奖励函数缺陷现象。

### 用途

可用于搭建强化学习游戏研究环境；集成工具支持创建存档状态、定位内存、设计场景，并录制仅含起始状态和按键序列的 movie 文件，便于可视化智能体行为和收集人类输入作训练数据。

### 证据与限制

部分游戏集成（含 data/experimental 文件夹中的游戏）处于 beta 状态；代码暂时只在分支上提供，需等 Retro Contest 结束后才合并。官方指出稀疏奖励或需数秒以上规划的游戏，现有算法难以应对，攻克完整数据集可能需要尚未开发的新技术。

[原文](https://openai.com/index/gym-retro)
