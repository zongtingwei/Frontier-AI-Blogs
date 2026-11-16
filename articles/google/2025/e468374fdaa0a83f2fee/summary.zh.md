---
article_id: e468374fdaa0a83f2fee
source_content_hash: f52733dbbcbefcea375e9769bc878e402f999725eb4cb7ac22875b28195c09fe
generated_at: '2026-11-16T11:21:47+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: f52733dbbcbefcea375e
source_anchor: Uploaded files can be up to 100 MB and 90 seconds long.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:47+00:00'
  source_content_hash: f52733dbbcbefcea375e9769bc878e402f999725eb4cb7ac22875b28195c09fe
  reading_scope: full_text
---

# Gemini 应用通过 SynthID 检测 Google AI 生成的视频内容

博客介绍，当时用户可在 Gemini 应用上传视频，询问其是否由 Google AI 生成或编辑；系统扫描音轨与画面中的不可感知 SynthID 水印，并结合推理指出检测到相关内容的片段。上传限制为100 MB、90秒，图像与视频验证当时覆盖 Gemini 应用支持的全部语言和国家。

**阅读价值：**可用于了解 Google AI 内容来源检查的操作方式，以及如何分别定位音频与画面中的水印片段。

**证据与限制：**该功能检查的是 Google AI 的 SynthID 水印，不能据此认定未检测到水印的视频就是真实内容或未使用其他 AI；正文未提供检测准确率或漏检率。

[原文](https://blog.google/innovation-and-ai/products/verify-google-ai-videos-gemini-app)
