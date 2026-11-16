# Gemini 3.5 Flash 模型卡报告

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/eed86d38a5f69732eea4ef3dd5662e526496a77d1cdf61679319d45461a2c195.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：Updated 19 May 2026

报告介绍 Gemini 3.5 Flash 是 Gemini 3 系列中基于 Gemini 3 Flash 的原生多模态推理模型，支持文本、图像、音频和视频输入，上下文窗口最高 1M token，输出为 64K token 文本，并提供 thinking levels 以调节质量、成本与延迟的权衡。模型于 2026 年 5 月发布，通过 Gemini App、Gemini API、Google AI Studio、Google Search AI Mode 等渠道分发。评测覆盖推理、编码、智能体工具使用、多模态、多语言与长上下文。自动化安全评测显示相比 Gemini 3 Flash：文本安全 -3.9%、多语言安全 -2.6%、图像安全 0%、语气 +8.9%、非正当拒绝 +0.8%（non-egregious），人工复核认为安全分数下降多为误报或不严重。人工红队测试（含儿童安全）达到发布阈值，未发现严重问题；Frontier Safety 方面报告称其不太可能达到任何 Critical Capability Levels，网络（cyber）领域额外测试仍低于 CCL。模型架构、训练数据、硬件与已知限制等细节均指向 Gemini 3 Flash 模型卡。

### 用途

可用于快速了解该模型当时的输入输出规格（1M token 上下文、64K 输出）、分发渠道、自动化安全评测的具体分数变化，以及 Frontier Safety 评估的结论与依据。

### 证据与限制

报告多次将架构、训练数据、硬件、已知限制和安全政策细节转引至 Gemini 3 Flash 与 Gemini 3.1 Pro 模型卡，本文未包含这些内容；基准测试具体分数未在文中列出；安全评测为自动化结果，作者声明其与旧版模型卡结果不直接可比；Frontier Safety 结论基于对 Gemini 3.1 Pro 的评估外推。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-5-Flash-Model-Card.pdf)
