# Gemini Robotics 1.5 技术报告：多本体 VLA 模型与具身推理模型

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/b41a2f732f4755c7564b973bcc6ff8aebf3bb9a9f163328437e89533d372b2f4.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：Updated 25 September 2025

报告介绍 Gemini Robotics 1.5 模型家族：GR 1.5 是多本体 Vision-Language-Action（VLA）模型，采用新架构和 Motion Transfer（MT）机制，可在无需针对具体机器人后训练的情况下控制 ALOHA、Bi-arm Franka 和 Apollo 人形机器人，并支持跨本体零样本技能迁移；GR-ER 1.5 是具身推理 VLM，在 15 个学术基准上取得当时最优具身推理成绩，同时保留通用能力。核心创新还包括 Thinking VLA：在动作间穿插自然语言思考轨迹，在多步基准上显著提升任务进度分（如 ALOHA 多步任务 0.55 对 0.26）。两者组合成智能体系统（GR-ER 1.5 作编排器、GR 1.5 作动作模型），在 8 个长时程任务上进度分常接近 80%，明显高于仅用 Thinking VLA（最高 44%）或用 Gemini 2.5 Flash 编排的基线。开发中超过 90% 评测回合使用 MuJoCo 仿真，且仿真与真机评测保持排名一致性。

### 用途

了解多本体机器人基础模型的训练方法（Motion Transfer）、思考机制对多步任务的作用、具身推理基准设计（复杂指向、成功检测、进度理解）以及安全评测（ASIMOV-2.0、自动红队）的具体做法和量化结果，可用于机器人 VLA 研究与评测方案设计参考。

### 证据与限制

所有结果为报告方在自有三个机器人平台上的评测，长时程任务部分对 Bi-arm Franka 做了额外后训练，与 GRoD 基线比较并非完全对等（数据量和发布时间不同）；MT 机制在人形等本体差距较大时效果减弱；报告自述 GR 1.5 的灵巧性与上一代持平；评测大量依赖仿真，真机测试仍是确定模型质量所必需；安全机制为评估性结果，不等于实际部署安全。

[原文](https://storage.googleapis.com/deepmind-media/gemini-robotics/Gemini-Robotics-1-5-Tech-Report.pdf)
