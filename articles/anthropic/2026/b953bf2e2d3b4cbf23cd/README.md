# Claude Code 目标命令持续运行至条件达成

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-11

博客介绍，当时可通过 /goal 指定完成条件，例如所有测试通过，Claude Code 会持续循环直到条件满足，无需用户不断下达后续指令。运行中的浮层显示已用时间、轮次和 token 数量；该功能支持交互式会话、-p 和 Remote Control。

### 用途

可将具有明确完成条件的重复跟进任务交给持续循环执行，同时通过浮层检查运行进度和 token 消耗。

### 证据与限制

完成条件需要用户明确指定；博客仅描述命令行为，未提供任务成功率、适用任务范围或资源上限。

[原文](https://claude.com/changelog/claude-code-goal-command)
