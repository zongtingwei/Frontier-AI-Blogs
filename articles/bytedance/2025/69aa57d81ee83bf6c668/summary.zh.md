---
article_id: 69aa57d81ee83bf6c668
source_content_hash: b448099c049e415d28d8e1449a6e672ea98fef7ec9835f3ea8f14eaecedeb20b
generated_at: '2026-12-17T05:37:27+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: b448099c049e415d28d8
source_anchor: Designed a two-stage contrastive learning training pipeline with meticulously
  constructed training data
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:37:27+00:00'
  source_content_hash: b448099c049e415d28d8e1449a6e672ea98fef7ec9835f3ea8f14eaecedeb20b
  reading_scope: full_text
---

# Seed1.5-Embedding 检索模型的训练方法与榜单结果

字节跳动 Seed 团队介绍基于 Seed1.5 的 MoE 双塔嵌入模型，通过双向注意力、两阶段对比学习、难负例迭代挖掘与假负例过滤，并分别构造通用和推理密集型检索数据。MRL 支持256至2048维向量，文档塔不使用提示词以复用向量。官方报告其在 MTEB、CMTEB 和 BRIGHT 上取得当时 SOTA，消融显示预微调、负例处理和合成数据改善不同检索任务。

**阅读价值：**可用于设计检索或 RAG 嵌入模型的训练流程，具体参考损失函数、负例处理、推理检索数据构造及向量维度与存储开销的权衡。

**证据与限制：**榜单与消融结果均为团队报告，部分具体数值仅以图片呈现；中文检索未使用合成数据，榜单提升也不能直接等同实际搜索收益。火山方舟 API 可用是当时的产品表述。

[原文](https://seed.bytedance.com/en/blog/bytedance-s-seed1-5-embedding-model-achieves-sota-in-retrieval-training-details-unveiled)
