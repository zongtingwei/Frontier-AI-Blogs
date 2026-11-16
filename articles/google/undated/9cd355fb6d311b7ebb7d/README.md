# Gemini Robotics-ER 2 模型卡（技术报告）

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/ee70c1f2fed8ff9f57327eff04a6c252adee215e564524de5fd7dd018751c63b.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：Updated 30 July 2026

报告介绍 Gemini Robotics ER（Embodied Reasoning）2，一个增强空间、时间与物理推理能力的视觉语言模型，基于 Gemini 3.5 Flash 构建，训练时在 Gemini 3.5 训练数据基础上加入了具身推理任务相关数据集。输入支持文本、图像、视频、音频交错，上下文窗口最高 128k，输出为文本，最高 64K token。模型使用 Google TPU 训练，软件栈为 JAX 与 ML Pathways。分发渠道包括 Google AI Studio、Gemini API 及 Gemini Enterprise Agent Platform（private preview）。模型专注机器人相关推理，包括视觉、空间与时间理解、工具编排和物理智能体的成功检测。评测结果与安全评测结果均指向发布帖中的图 1-4 与图 5，报告本身未列出具体数值。

### 用途

可用于快速了解该模型的输入输出规格、架构基础、训练硬件与软件栈、分发渠道，以及机器人场景下的预期用途和禁用范围（如医疗、交通等安全关键场景）。

### 证据与限制

报告未给出具体评测数值与已知局限细节，均需参照发布帖和 Gemini 3.5 Flash 模型卡；使用时须遵守服务条款，且不得用于故障可能导致死亡、人身伤害或财产损失的安全关键应用。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Robotics-ER-2-Model-Card.pdf)
