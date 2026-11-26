# Gemini Omni 1.2 Flash 模型卡：对话式视频生成与编辑

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/a9e0417b3f941e529f86d2a91d0ee07e6482b3871579e350b1f54cb205a6d1e7.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2026-11-05

报告介绍 Gemini Omni 1.2 Flash，一款基于 Gemini Omni Flash 的多模态视频生成与编辑模型。输入支持文本、图像、音频和视频文件，输出为带音频的高质量、高分辨率视频，可通过对话方式编辑视频，并声称能遵循简单和复杂指令、模拟真实世界物理。模型通过 Gemini App、Google AI Studio、YouTube、Google Flow、Vertex AI、Gemini API 等渠道分发。模型架构、训练数据、硬件、软件、已知局限、安全政策等信息均引用 Gemini Omni Flash 模型卡。安全方面采用预训练阶段的多样化合成字幕和后训练阶段的生产过滤器，输出带 SynthID 水印。其修改人物语音的能力目前被限制开放。前沿安全评估依托 Frontier Safety Framework 下对 Gemini 3.1 Pro 与 Gemini 3.7 Flash 的评测，二者未达到任何 Tracked 或 Critical Capability Levels（T/CCL），报告据此推断 Gemini Omni 1.2 Flash 也 unlikely 达到任何 T/CCL。

### 用途

可了解该报告时点模型卡的输入输出规格、分发渠道、视频编辑语音改动的限制状态，以及前沿安全评估的间接推断逻辑和 SynthID 水印等缓解措施。

### 证据与限制

模型架构、训练数据、硬件、已知局限、可接受用途、安全评估方法均转引 Gemini Omni Flash 模型卡，本报告未给出独立细节。前沿安全结论基于对 Gemini 3.1 Pro 和 Gemini 3.7 Flash 的评估外推，属推断而非对该模型本身能力的直接评测。报告未提供具体评测数值。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Omni-Flash-Model-Card.pdf)
