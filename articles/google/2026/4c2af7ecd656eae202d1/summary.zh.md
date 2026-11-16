---
article_id: 4c2af7ecd656eae202d1
source_content_hash: 8f000a03c1a47d5a0526710a65344a81610b607813f092eceaab9cf8dbcd56a3
generated_at: '2026-11-16T12:48:01+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 8f000a03c1a47d5a0526
source_anchor: maps text, images, videos, audio and documents into a single, unified
  embedding space
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:48:01+00:00'
  source_content_hash: 8f000a03c1a47d5a0526710a65344a81610b607813f092eceaab9cf8dbcd56a3
  reading_scope: full_text
---

# Gemini Embedding 2：首个原生多模态嵌入模型

博客介绍 Gemini Embedding 2，基于 Gemini 架构的完全多模态嵌入模型，以 Public Preview 通过 Gemini API 和 Vertex AI 发布。模型将文本（8192 token）、图像（每次最多 6 张 PNG/JPEG）、视频（最长 120 秒 MP4/MOV）、音频（无需转写）和 PDF（最多 6 页）映射到统一嵌入空间，支持 100 多种语言和交错输入，采用 MRL 支持从默认 3072 降维至 1536/768。博客称其在文本、图像和视频任务上超越领先模型，并引用合作方案例。

**阅读价值：**为构建跨模态 RAG、语义搜索与数据聚类的开发者提供模态限制、维度选项和集成方式（LangChain、LlamaIndex、Weaviate 等）等实操参考。

**证据与限制：**当时处于 Public Preview 阶段；性能与延迟数字（如合作方 Recall@1 提升）为厂商或早期用户自报，非独立验证。

[原文](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-embedding-2)
