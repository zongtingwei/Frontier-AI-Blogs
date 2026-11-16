# SynthID Detector：集中检测文本、图像、音频与视频水印

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-05-20

Google介绍SynthID Detector验证门户：上传文本、图像、音频或视频后扫描SynthID水印，并标出更可能含水印的部分，其中音频可定位片段、图像可标示区域。官方称已有超过100亿项内容嵌入SynthID水印，覆盖Gemini、Imagen、Lyria和Veo等模型生成的内容。门户当时向早期测试者推出，同时介绍文本水印开源、与NVIDIA的视频水印合作，以及与GetReal Security的内容验证合作。

### 用途

为记者、媒体人员和研究者提供检查SynthID水印及定位相关片段的工作流参考，也展示生成端嵌入水印与验证端检测相配合的实现路径。

### 证据与限制

检测针对SynthID水印，不能据此识别所有AI生成内容，也不能把未检测到水印解释为内容由人类创作。文章未提供误报率、漏报率或不同变换下的量化结果；门户当时仍处于早期开放阶段。

[原文](https://blog.google/innovation-and-ai/products/google-synthid-ai-content-detector)
