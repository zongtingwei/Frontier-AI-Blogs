---
article_id: e1a4961f4943820d0267
source_content_hash: 7c59c2c0b9ccf5cf26917bfd2410f376ececd9cf33867e3cf0e2aefb81bfb0cd
generated_at: '2026-11-16T08:43:59+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7c59c2c0b9ccf5cf2691
source_anchor: a powerful embedding model built on Seed1.6-Flash
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:43:59+00:00'
  source_content_hash: 7c59c2c0b9ccf5cf26917bfd2410f376ececd9cf33867e3cf0e2aefb81bfb0cd
  reading_scope: full_text
---

# 基于 Seed1.6-Flash 构建的 Seed-1.6-Embedding 向量模型发布

博客介绍字节跳动 Seed 团队发布基于 Seed1.6-Flash 的向量模型 Seed-1.6-Embedding，采用双塔结构，从 [EOS] token 的最后隐层向量提取嵌入。训练分三个阶段：纯文本对比学习、千万级图文与视频文本对的多模态对齐训练、面向多任务场景的微调。官方报告模型在 CMTEB 中文榜单取得 75.62 分、MMEB_v2 Image 榜单 77.78 分（领先第二名 5.6 分）、Video 榜单领先第二名 20.1 分，支持文本、图像、视频混合检索及 [2048, 1024] 维度设置。

**阅读价值：**可用于了解基于 VLM 构建多模态向量模型的三阶段训练流程与数据构造方法，以及检索、分类、语义匹配等任务的嵌入模型选型参考；API 当时通过火山引擎（Model ID: doubao-embedding-vision-250615）提供。

**证据与限制：**性能数据为官方自报的榜单成绩，截至 2025-06-28，未含第三方复现；数据集细节与负样本挖掘策略描述较概括，未提供完整消融实验。

[原文](https://seed.bytedance.com/en/blog/built-on-seed1-6-flash-seed-1-6-embedding-launched)
