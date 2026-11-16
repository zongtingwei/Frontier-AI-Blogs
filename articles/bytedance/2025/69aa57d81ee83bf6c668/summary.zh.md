---
article_id: 69aa57d81ee83bf6c668
source_content_hash: 916899e6348b794f27ea929eef27f6c782b1f9102b18dc182d9d36eac2246b31
generated_at: '2026-11-16T13:19:38+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 916899e6348b794f27ea
source_anchor: Seed1.5-Embedding has achieved state-of-the-art (SOTA) performance
  in both Chinese and English tasks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:19:38+00:00'
  source_content_hash: 916899e6348b794f27ea929eef27f6c782b1f9102b18dc182d9d36eac2246b31
  reading_scope: full_text
---

# ByteDance Seed1.5-Embedding：面向通用与推理检索的嵌入模型

ByteDance Seed 团队介绍了 Seed1.5-Embedding 的训练方法：两阶段对比学习、推理密集型检索数据、MoE 架构和 Matryoshka Representation Learning，并通过硬负样本挖掘、假负样本过滤与合成数据优化检索。博客报告该模型在中文和英文 MTEB 任务，以及英文 BRIGHT 推理密集型检索榜单上达到 SOTA；API 当时已在 Volcano Ark 提供。

**阅读价值：**可用于搜索、RAG、推荐、分类和聚类等向量检索系统；MRL 支持 256、512、1024、2048 维表示，以在效果和存储之间取舍。

**证据与限制：**SOTA、领先幅度和效率结论来自团队在 MTEB 与英文 BRIGHT 上的报告；BRIGHT 不是中文榜单，博客未提供完整可复现实验配置或独立评测。

[原文](https://seed.bytedance.com/en/blog/bytedance-s-seed1-5-embedding-model-achieves-sota-in-retrieval-training-details-unveiled)
