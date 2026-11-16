---
article_id: 6ca3003bede8adec2e7a
source_content_hash: 2e4c19d4dc0ff51192af075338cf69b9e37a9ee1b79c5a3295139b5cde3e9a22
generated_at: '2026-11-16T11:26:43+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 2e4c19d4dc0ff51192af
source_anchor: Gemini will check for the SynthID watermark and use its own reasoning
  to return a response
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:26:42+00:00'
  source_content_hash: 2e4c19d4dc0ff51192af075338cf69b9e37a9ee1b79c5a3295139b5cde3e9a22
  reading_scope: full_text
---

# Gemini 应用引入 SynthID 图像核验，并推进 C2PA 来源信息

博客介绍在 Gemini 应用上传图片并提问，由系统检测 SynthID 不可见水印、结合模型推理，判断图片是否由 Google AI 生成或编辑；官方称自2023年推出以来，已有超过200亿件 AI 内容加入该水印。文章另宣布当周开始为部分产品中的 Nano Banana Pro 图像嵌入 C2PA 元数据，并计划扩展至音视频、搜索及基于 C2PA 凭证的外部来源核验。

**阅读价值：**可用于理解图像来源核验流程，以及 SynthID 水印检测与 C2PA 来源元数据的不同用途，帮助媒体和内容审查人员判断工具的覆盖范围。

**证据与限制：**当时发布的核验主要针对 Google AI 图像；音视频、更多入口和外部生态来源核验仍属后续计划。本文未给出检测准确率、漏检率或误报率，未检出水印不能证明内容未经 AI 处理。

[原文](https://blog.google/innovation-and-ai/products/ai-image-verification-gemini-app)
