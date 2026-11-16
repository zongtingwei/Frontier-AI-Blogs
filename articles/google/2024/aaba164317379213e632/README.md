# SIMA：面向 3D 虚拟环境的通用 AI 智能体

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-03-13

DeepMind 介绍 SIMA（Scalable Instructable Multiworld Agent），一个通过屏幕图像与自然语言指令、以键盘鼠标输出操控角色的 3D 通用智能体，无需游戏源代码或专用 API。团队与八个游戏工作室合作，在九款游戏（如 No Man's Sky、Teardown）和包括 Unity 建造实验室在内的四个研究环境中训练，通过记录玩家间的语言指导获得数据。评测覆盖约 600 项可在约 10 秒内完成的基础技能和近 1500 个任务；多游戏训练的 SIMA 显著优于单一游戏专训智能体，在未见过的游戏上也接近专训水平。

### 用途

展示仅凭图像与语言这一人类通用接口实现跨环境迁移的智能体设计范式，其数据收集方法和评测设置可供智能体与具身研究参考。

### 证据与限制

属早期研究，当前仅评估约 10 秒完成的简单技能，未达人类水平，也未处理需要高级规划的多步任务；性能依赖语言训练，无语言输入时行为合适但缺乏目标性。

[原文](https://deepmind.google/blog/sima-generalist-ai-agent-for-3d-virtual-environments)
