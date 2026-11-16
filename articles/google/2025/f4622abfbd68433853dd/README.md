# Gemini Robotics 1.5双模型推进机器人规划与行动

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-09-25

博客介绍协同工作的两款模型：Gemini Robotics-ER 1.5负责空间推理、工具调用和多步规划，Gemini Robotics 1.5将视觉与指令转为电机命令，可先进行自然语言推理并跨机器人形态迁移动作。官方报告ER模型在15项学术基准及内部测试中达到当时最佳汇总表现，并展示ALOHA 2、Apollo和Franka之间的迁移；同时发布升级版ASIMOV语义安全基准。

### 用途

为高层推理与低层VLA执行分工、长任务拆解、跨本体技能迁移及语义安全评测提供具体架构和测试参考。

### 证据与限制

性能与迁移主要来自官方基准和演示，不能据此推断真实部署的普遍成功率或安全性。博客发布时ER 1.5经Gemini API开放，Robotics 1.5仅向部分伙伴开放；低层避碰等仍依赖机载安全子系统。

[原文](https://deepmind.google/blog/gemini-robotics-15-brings-ai-agents-into-the-physical-world)
