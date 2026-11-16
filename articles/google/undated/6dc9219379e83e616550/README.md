# PaliGemma 1 模型卡：3B 视觉语言模型说明

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 HTML](files/dece8a3374eb4403ea766427ea410429354bbad40baab6ba2259e5c0a18b74cc.html?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：Updated 25 February 2025

报告介绍 PaliGemma，一个约30亿参数的视觉语言模型，由 SigLIP-So400m/14 图像编码器与基于 Gemma-2B 初始化的 Transformer 解码器组成，遵循 PaLI-3 训练方案。输入为图像加文本，输出为文本，支持多语言，面向图像与短视频描述、视觉问答、文本阅读、目标检测和分割等任务的微调迁移。预训练数据包括 WebLI、CC3M-35L、VQ²A-CC3M-35L/VQG-CC3M-35L、OpenImages 和 WIT，其中 WebLI 经过色情图像、文本安全、毒性（Perspective API）、个人信息（Cloud DLP API）等过滤。训练使用 TPUv5e 硬件及 JAX、Flax、TFDS 和 big_vision 软件栈。报告给出单任务微调基准：如 COCO captions CIDEr 141.92（224）/144.60（448）、VQAv2 准确率 83.19/85.64、TextVQA 准确率 55.47/73.15/76.48（224/448/896）、DocVQA ANLS 43.74/78.02/84.77，分辨率提升对 OCR 类文档任务收益明显；视频任务如 MSR-VTT 描述 CIDEr 70.54。安全评估包括内部红队测试及 FairFace 数据集上用 Perspective API 测量生成文本的毒性等指标，各项最高值均在约0.2%以下。报告明确指出该模型主要定位为微调用的预训练底座，零样本性能可能落后于通用模型，且非多轮对话模型。

### 用途

为使用或微调 PaliGemma 的开发者与研究者提供模型架构、预训练数据组成、数据过滤措施、各分辨率下的任务基准分数与已知限制，可用于选择任务适配分辨率、了解安全评估方法及开源微调代码位置（big_vision 仓库）。

### 证据与限制

报告数据为官方在特定基准上微调后的评测结果，各基准训练数据已从预训练集中显式移除；视频中只报告 224 分辨率单点结果；安全指标基于 FairFace 子群与 Perspective API 阈值0.8的测量；报告说明模型可能产生错误或过时事实陈述，缺乏常识推理能力，零样本性能可能落后于通用模型；报告不构成对下游部署效果的保证。

[原文](https://ai.google.dev/gemma/docs/paligemma/model-card)
