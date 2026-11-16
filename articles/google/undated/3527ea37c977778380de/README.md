# Gemini 2.0 Flash-Lite 模型卡：低成本多模态模型的技术报告

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/fafcad388912b4108943b9332399c34e55001e102cb67432a78e32d05db62757.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：Updated 10 April 2025

该报告介绍 Gemini 2.0 Flash-Lite，属于 Gemini 2.0 系列，定位为谷歌最具成本效率、面向低成本工作流的模型。模型基于稀疏 Mixture-of-Experts（MoE）Transformer 架构，支持文本、图像、音频和视频输入，上下文窗口为 1,048,576 token，输出上限 8,192 token，知识截止日期为 2024 年 6 月。训练与推理使用第六代 Trillium TPU，软件栈为 JAX 和 ML Pathways；预训练数据涵盖网页文档、代码、图像、音频和视频，后训练包含指令微调、人类偏好与工具使用数据，并经去重、安全和质量过滤。基准评测显示，在相同速度和成本下，该模型在多数基准上优于 Gemini 1.5 Flash，例如 MMLU-Pro 71.6%（1.5 Flash 为 67.3%）、MATH 86.8%、Bird-SQL (Dev) 57.4%、MMMU 68.0%，但 MRCR (1M) 长上下文为 58.0%，低于 1.5 Flash 的 71.9%，LiveCodeBench (v5) 28.9% 也低于 1.5 Flash 的 30.7%。安全方面，报告列出训练期自动评测相对 Gemini 1.5 Pro 002 的变化（如 Text to Text Safety 违规率下降 1.40%，Instruction Following 下降 1.10%），保障评估发现多数模态违规率低于 Gemini 1.5 Pro，图像到文本有小幅回退；主要安全局限为过度拒绝和语气问题。报告还说明模型功能少于 Gemini 2.0 Flash，缺少多模态 API 支持等。

### 用途

帮助开发者了解该模型在 Gemini 2.0 系列中的定位、输入输出规格与硬件背景，并借助报告中的跨模型基准对比表（通用、代码、推理、数学、多语言、长上下文、图像、音频、视频）判断其是否适合低成本、高吞吐的应用场景；安全评测结果和已知局限也可用于部署前的风险评估。

### 证据与限制

数据来自谷歌官方模型卡，基准结果为官方自报，部分结果标注为 Public Preview 阶段，正式版本表现可能不同；与 Gemini 2.0 Flash 相比功能较少（如缺多模态 API 支持），长上下文 MRCR 和 LiveCodeBench 成绩低于 Gemini 1.5 Flash；知识截止日期为 2024 年 6 月；模型存在幻觉、因果理解与复杂逻辑推理等基础模型通用局限，并有过度拒绝倾向。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-0-Flash-Lite-Model-Card.pdf)
