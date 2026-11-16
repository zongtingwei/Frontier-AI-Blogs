# Gemini Robotics-ER 1.6 模型卡：具身推理机器人模型说明

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/a8e5bd114c0fee3cd25d518a3168579c9e649a39b4f8fe348fb01e82abc29b43.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：Updated 20 April 2026

报告介绍 Gemini Robotics-ER（Embodied Reasoning）1.6，一个基于 Gemini 3.0 Flash 的视觉-语言模型，用于增强空间与物理推理能力，发布于2026年4月。输入支持文本、图像、音频和视频，上下文窗口达128k token，输出文本最多64K token；模型在 Gemini 3.0 训练数据集及额外的具身推理任务数据集上训练，使用 Google TPU 训练，软件栈为 JAX 和 ML Pathways。报告称该模型专注于机器人关键推理任务，包括视觉与空间理解、任务规划及成功检测。评测方法和结果未在模型卡中直接列出，需参见发布文章中的 Figure 1、Figure 2 与 Figure 3。安全方面，报告称模型在对抗性空间推理任务上符合 Gemini 安全政策，相比前代在遵守物理安全约束方面有显著改进，并测试了模型在以人为中心的场景中识别安全隐患的能力。

### 用途

开发者可通过模型卡快速了解该机器人具身推理模型的输入输出规格、上下文窗口、训练硬件与软件栈、预期用途（视觉与空间理解、任务规划、成功检测）以及禁止在安全关键场景使用的边界条件。

### 证据与限制

模型卡未直接给出评测数值，评测程序与结果均指向发布文章中的图表；训练数据细节和已知局限均转引 Gemini 3.0 Flash 模型卡。模型明确不得用于医疗、交通等安全关键应用；伦理风险评估沿用 Gemini ER 1.5 报告的内容，属当时官方自述，无独立验证。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Robotics-ER-1-6-Model-Card.pdf)
