---
article_id: ac3cfd0cc9d0d9918b01
source_content_hash: 7f000fb2e572b770db6e08eaa4618720ad04d9a9eb6ed43938474c57ed34d02c
generated_at: '2026-11-18T03:09:53+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 7f000fb2e572b770db6e
source_anchor: It maps text, images, audio, and video, or any combination of them
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-18T03:09:53+00:00'
  source_content_hash: 7f000fb2e572b770db6e08eaa4618720ad04d9a9eb6ed43938474c57ed34d02c
  reading_scope: full_text
---

# EmbeddingGemma 2技术报告介绍

这篇短介绍称，EmbeddingGemma 2把原纯文本开放嵌入模型扩展到原生多模态，将文本、图像、音频、视频或其组合映射到同一嵌入空间，同时压缩骨干模型。官方技术报告提供训练策略、评测方法与实验结果，模型方法结合Gemma 4和Gemini Embedding 2技术，另附五分钟讲解。

**阅读价值：**需要核查EmbeddingGemma 2训练配方、统一向量空间设计或评测设置的读者，可据文中入口查阅技术报告，而非仅依赖发布简介。

**证据与限制：**该页只是报告与视频导览，没有列出具体实验数值、基准结果或对比结论，不能据此判断模型性能优势；多模态与压缩表述均来自官方简介。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2-technical-report)
