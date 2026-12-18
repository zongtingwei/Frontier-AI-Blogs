# MLSH：元学习共享层级的强化学习算法介绍

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-10-26

博客介绍 OpenAI 开发的层级强化学习算法 meta-learning shared hierarchies（MLSH）：master 策略每 N 个时间步（如 N=200）切换一次子策略，把约 2000 步的低层动作搜索压缩为约 10 步的高层动作序列。算法在 9 个迷宫的 AntMaze（MuJoCo Ant）任务分布上训练，共享子策略并反复为每个采样任务训练新的 master 策略，自动发现向不同方向行走和爬行的子策略，可在未见过的新导航任务上快速学习。

### 用途

了解如何通过任务分布上的元学习自动发现层级策略结构，无需手工设计层级；博客附上 MLSH 训练代码和自建 MuJoCo 评估环境，可用于复现或研究层级强化学习。

### 证据与限制

实验仅限于博客所述的 AntMaze 导航类任务（9 个迷宫分布），结果是官方报告，未涉及其他任务域或第三方验证。

[原文](https://openai.com/index/learning-a-hierarchy)
