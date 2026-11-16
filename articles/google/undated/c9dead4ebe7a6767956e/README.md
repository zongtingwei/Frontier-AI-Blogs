# Gemini Robotics On-Device 2 模型报告：端侧 VLA 机器人操作模型

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/d7fe703c0fba456137c7e9cd7c22c997c78e67a24be6a44ed1078b25a492a568.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：Updated 30 July 2026

报告介绍 Gemini Robotics On-Device 2，一个基于 Gemma 端侧模型和 Gemini Robotics 1.5 技术的视觉-语言-动作（VLA）模型，用于通用机器人操作，可在本地设备上高效推理。输入为文本、图像和机器人本体感知数值，输出为机器人动作数值。训练数据包含图像、文本和机器人传感器与动作数据，经去重、安全过滤和质量过滤处理，使用 TPU、JAX 和 ML Pathways 训练，仅向 Trusted Testers 分发。评测覆盖仿真和真机基准，考察场景、指令和动作泛化及分布外指令遵循。报告称在多种机器人本体上相比 On-Device 1 有显著性能提升，对仅在后期训练中引入的新平台学习更快且最终成功率明显更高。模型在域内任务上可与更大模型（如 Gemini Robotics VLA）取得接近结果，适合双臂机器人。已知限制包括对分布外任务泛化能力不足，以及难以控制高自由度机器人。

### 用途

帮助机器人开发者和测试者了解该端侧 VLA 模型的架构、输入输出格式、训练与评测设置、适用场景（双臂站立操作任务）及已知限制，用于评估是否在本地设备部署该模型及设计分层安全方案（语义安全、底层控制器与硬件安全机制）。

### 证据与限制

报告仅概要描述评测方法，数据缩放对比以图表呈现但未给出具体数值；结果主要基于站立双臂操作任务评测，移动平台和全身控制相关风险不在当前评估范围；模型仅向 Trusted Testers 提供，安全评测包括碰撞率、运动质量等指标但未列出具体数据。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Robotics-On-Device-2-Model-Card.pdf)
