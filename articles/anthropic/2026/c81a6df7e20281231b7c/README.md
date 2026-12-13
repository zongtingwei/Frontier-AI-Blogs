# 用 Claude Code 多日自主运行实现可微分宇宙学 Boltzmann 求解器

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-03-23

博客介绍 Discovery 团队研究员 Siddharth Mishra-Sharma 用 Claude Code 在 HPC 集群上以多日自主代理工作流（CLAUDE.md 计划文件、CHANGELOG.md 进度记忆、基于 CLASS 参考实现的测试 oracle、Git 协调、Ralph loop 防提前停止）实现 JAX 可微分宇宙学 Boltzmann 求解器 clax。该任务超出作者核心领域，代理几天内达到与 CLASS 参考实现亚百分比精度的吻合。

### 用途

提供了一套可在学术实验室复用的长时间自主代理编码工作流模板，包括进度文件、测试 oracle、SLURM/tmux 执行循环和编排模式的具体做法；对想用代理完成目标明确、可量化的科学计算任务（如数值求解器重写、遗留代码迁移）的读者有直接操作参考。

### 证据与限制

结果由博客作者自报：求解器并非生产级，并非在所有参数区间都达到与 CLASS 的可接受精度；开发过程中测试覆盖曾有明显缺口，代理也会犯领域内初学者错误。达到亚百分比精度属单一项目的经验展示，能否推广到其他科学任务需自行验证。

[原文](https://www.anthropic.com/research/long-running-claude)
