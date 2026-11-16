---
article_id: 16ba0e86712a4f13ba8c
source_content_hash: c7b5e57b49d28a18625de002f9fa7022d00431d18809d567b6e1a0a0f52150a8
generated_at: '2026-11-16T13:02:18+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: c7b5e57b49d28a18625d
source_anchor: Qwen-Image-Edit supports both low-level visual appearance editing
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:02:18+00:00'
  source_content_hash: c7b5e57b49d28a18625de002f9fa7022d00431d18809d567b6e1a0a0f52150a8
  reading_scope: full_text
---

# Qwen-Image-Edit：更高质量与效率的图像编辑

Qwen-Image-Edit 基于 20B Qwen-Image，将文字渲染能力扩展到图像编辑，并同时使用 Qwen2.5-VL 进行视觉语义控制、VAE Encoder 进行视觉外观控制。博客展示了语义编辑、外观编辑、中英文文字修改、对象旋转、风格迁移、背景和服装调整，以及通过连续局部编辑逐步修正书法字符的案例。原文称其在多个公开图像编辑基准上达到 SOTA，并可通过 Qwen Chat 的“Image Editing”功能体验。

**阅读价值：**适合需要保持主体语义、局部修改图像、编辑海报文字、进行风格化创作或逐步修正生成错误的图像工作流。

**证据与限制：**SOTA 和案例结论来自博客及其展示图片，原文未提供完整基准分数、失败率、适用分辨率或不同编辑指令下的稳定性；展示效果不等于所有图像都能保持未编辑区域完全不变。

[原文](https://qwenlm.github.io/blog/qwen-image-edit)
