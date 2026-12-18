---
article_id: 4b512fbdde871c84489d
source_content_hash: aedf5aadd212551abea927cdae21b112f7cf36043579704c5dcb211c01dccaeb
generated_at: '2026-12-18T01:54:22+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: aedf5aadd212551abea9
source_anchor: mapping medical images, clinical text, and single-cell gene expression
  profiles
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-18T01:54:22+00:00'
  source_content_hash: aedf5aadd212551abea927cdae21b112f7cf36043579704c5dcb211c01dccaeb
  reading_scope: full_text
---

# EmbeddingGemma for Biomedicine 本地多模态检索模型

博客介绍这一开放轻量模型基于 Gemma 4，将医学影像、临床文本和单细胞基因表达映射到共享768维空间，支持本地检索、分类、聚类及与 MedGemma 2 配合的 RAG。文本与图文编码器分别为2.70亿和4.40亿参数，支持8192 token；官方模型卡称其在33项主要基准中32项优于基线，合成纵向病历问答使用前五条检索记录达95.0%，接近直接提供全部相关记录的97.4%。

**阅读价值：**适合医疗 AI 开发者在院内服务器、工作站或离线设备上构建隐私数据检索、相似病例搜索和可追溯 RAG，并可利用多种开源部署工具及示例。

**证据与限制：**基准结果和 RAG 提升均来自官方模型卡及合成问答评测，不等于湿实验、临床有效性或患者结局验证；四个演示仅作说明，并非完成或获批产品，实际部署仍受使用条款和本地任务验证约束。

[原文](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed)
