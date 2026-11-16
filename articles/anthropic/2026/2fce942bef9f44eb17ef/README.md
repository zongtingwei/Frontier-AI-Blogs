# 构建 always-on 智能体的五大核心原语

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-13

博客介绍 always-on 智能体的架构：智能体大部分时间休眠，由事件触发 run，在会话中执行任务并把状态写回存储。文章拆解五个核心原语——事件收件箱、定时器、记忆、权限和发件箱，并给出各自实现要点，如用数据库表做事件队列、单 worker 避免并发冲突、记忆只存无法再查询的信息、用代理注入凭据和延迟工具调用处理高风险操作。

### 用途

为需要在后台长期运行、主动触发的智能体（如定时提醒、后台监控类产品）提供可落地的架构参考，包括事件去重、批量合并事件、会话压缩、消息频率调优等具体工程实践建议。

### 证据与限制

内容为官方工程指南性质，基于 Claude 系产品（如 Claude Code 的 auto mode 与 memory 工具）的实践经验，具体成本数据（如 Opus 5.5 在某长程编码基准上每 solved task 成本较 Opus 5 降低 78%）来自官方基准报告，实际效果因工作负载而异。

[原文](https://claude.com/resources/articles/building-always-on-agents)
