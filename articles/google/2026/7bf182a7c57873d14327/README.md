# Nano Banana 3 图像模型：图层分离与精确编辑控制

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-08

博客介绍 Nano Banana 3 图像模型，主打精确创作控制：可通过点击、涂鸦或提示隔离单个对象、将平面图像拆分为背景/对象/文本图层并补全遮挡内容、支持十六进制码重新着色、透明背景导出，以及 SVG 输出实现可编辑文本和随场景变化的效果。改进方面包括多轮编辑一致性、主体跨场景一致性、文本渲染与图像内翻译、原生 1K/2K 输出并可放大至 4K 和 8K、多参考图风格控制，以及基于 Gemini 真实世界知识与网络搜索的渲染能力。模型将集成到 Adobe、Figma Weave、Comfy、Unreal Engine 等平台，所有生成或编辑的图像均带 SynthID 水印和 C2PA Content Credentials。

### 用途

了解该图像模型的具体编辑能力边界（图层拆分、局部编辑、品牌风格控制、SVG 文件输出）与 API 可用功能，便于评估是否适合设计、排版、贴纸制作等图像编辑工作流，并了解如何在 Gemini 应用、Google Search 或 SynthID Detector 中查验图像来源。

### 证据与限制

内容为 Google 官方产品发布博客，属厂商自述，未提供第三方评测或量化对比数据；具体功能因产品而异，部分功能需付费订阅或付费 API。

[原文](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3)
