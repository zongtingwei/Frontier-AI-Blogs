# Qwen-Robot Suite：面向物理世界智能的基础模型套件概览

[阿里 Qwen 博客索引](../../../../indexes/zh/qwen/README.md) · [按年份浏览](../../../../indexes/zh/qwen/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-16

博客介绍 Qwen-Robot Suite 由三个基础模型组成：Qwen-RobotNav 统一五个导航任务族（在 1560 万样本上训练），Qwen-RobotManip 通过统一 80 维状态-动作表示和相机坐标系 delta pose 在超过 38,100 小时开源数据上实现跨本体训练，Qwen-RobotWorld 用自然语言动作接口在 860 万视频-文本对语料上共训 20 余种本体的世界模型。三者以语言优先接口暴露给上层 Qwen 智能体（如 Qwen3.5 规划器分解子任务），博客报告 LIBERO-Plus 91.4%、RoboChallenge Table30 通用组第一（45% SR）、EWMBench 第一等结果。

### 用途

可快速了解该套件三个模型各自的定位、关键设计（可控观测协议、统一动作空间、语言动作接口）与组合成智能体系统的架构思路，便于决定深入阅读哪个技术博客或试用 Chat2Robot 演示。

### 证据与限制

所有性能数字为官方自报的评测基准或实机演示结果，湿实验与真机表现均由官方报告；Chat2Robot 仅支持 Qwen-RobotManip 且只用含 50 任务的 RoboTwin-Clean 数据训练，官方明确说明并非完善策略；导航智能体系统与 EQA 提升的具体技术细节博客称将在后续更新发布。

[原文](https://qwen.ai/blog?id=qwen-robotsuite)
