# Gemini 3 Pro Image 模型卡：图像生成与编辑能力报告

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/41109d8b6467be8aeb42df84132894a321d64145a4152ac2153211e2d018dea1.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：Updated 20 November 2025

报告介绍 Gemini 3 Pro Image，为基于 Gemini 3 Pro 的原生多模态图像生成与编辑模型，输入文本与图像（上下文窗口至 1M token），输出图像（64K token 输出），使用 TPU 训练，软件栈为 JAX 和 ML Pathways。评测以人工评估为主，包含新能力集（多角色编辑、图表编辑、文本编辑、信息图、涂鸦编辑、视觉设计等）和基于 Gemini 2.5 Flash Image 用例的回归集，并与 GPT-Image 1、Seedream v4 4k、Flux Pro Kontext Max 对比 Elo 分数。结果显示该模型在所有新能力和回归集上领先，多角色编辑 1213±16、图表编辑 1209±18、信息图 1268±17。报告同时列出已知局限：小字号文本渲染模糊、角色一致性不完美、基于遮罩/涂鸦编辑的指令遵循不全、偶发空间方位混淆，以及 3D 推理与事实性仍受限；知识截止日期为 2025 年 1 月。

### 用途

可用于了解该模型的能力范围、与竞品的 Elo 评测对比数据、已知质量短板（文本渲染、角色一致性、空间方位等）以及安全评测与缓解措施（数据过滤、SFT、RLHF、产品级过滤），为选型和风险判断提供依据。

### 证据与限制

评测结果为 Google 自报的人工评估 Elo 分数，属企业自报数据；训练数据细节引用 Gemini 3 Pro 模型卡而非本报告；知识截止日期为 2025 年 1 月；模型卡可能随模型更新而修订。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Image-Model-Card.pdf)
