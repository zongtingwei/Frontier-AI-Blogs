# Gemini 应用通过 SynthID 检测 Google AI 生成的视频内容

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-12-18

博客介绍，当时用户可在 Gemini 应用上传视频，询问其是否由 Google AI 生成或编辑；系统扫描音轨与画面中的不可感知 SynthID 水印，并结合推理指出检测到相关内容的片段。上传限制为100 MB、90秒，图像与视频验证当时覆盖 Gemini 应用支持的全部语言和国家。

### 用途

可用于了解 Google AI 内容来源检查的操作方式，以及如何分别定位音频与画面中的水印片段。

### 证据与限制

该功能检查的是 Google AI 的 SynthID 水印，不能据此认定未检测到水印的视频就是真实内容或未使用其他 AI；正文未提供检测准确率或漏检率。

[原文](https://blog.google/innovation-and-ai/products/verify-google-ai-videos-gemini-app)
