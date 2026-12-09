---
article_id: 7bf182a7c57873d14327
source_content_hash: 1a1cb3adfbcf5dcafa3652d0243eeca9be0473ab7c9372a4f45378ac37cfebe7
generated_at: '2026-12-09T00:48:36+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 1a1cb3adfbcf5dcafa36
source_anchor: introducing more granular controls, transparent backgrounds, reliable
  character consistency, and high-quality multi-turn edits
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T00:48:36+00:00'
  source_content_hash: 1a1cb3adfbcf5dcafa3652d0243eeca9be0473ab7c9372a4f45378ac37cfebe7
  reading_scope: full_text
---

# Nano Banana 3 图像模型：图层分离与精确编辑控制

博客介绍 Nano Banana 3 图像模型，主打精确创作控制：可通过点击、涂鸦或提示隔离单个对象、将平面图像拆分为背景/对象/文本图层并补全遮挡内容、支持十六进制码重新着色、透明背景导出，以及 SVG 输出实现可编辑文本和随场景变化的效果。改进方面包括多轮编辑一致性、主体跨场景一致性、文本渲染与图像内翻译、原生 1K/2K 输出并可放大至 4K 和 8K、多参考图风格控制，以及基于 Gemini 真实世界知识与网络搜索的渲染能力。模型将集成到 Adobe、Figma Weave、Comfy、Unreal Engine 等平台，所有生成或编辑的图像均带 SynthID 水印和 C2PA Content Credentials。

**阅读价值：**了解该图像模型的具体编辑能力边界（图层拆分、局部编辑、品牌风格控制、SVG 文件输出）与 API 可用功能，便于评估是否适合设计、排版、贴纸制作等图像编辑工作流，并了解如何在 Gemini 应用、Google Search 或 SynthID Detector 中查验图像来源。

**证据与限制：**内容为 Google 官方产品发布博客，属厂商自述，未提供第三方评测或量化对比数据；具体功能因产品而异，部分功能需付费订阅或付费 API。

[原文](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3)
