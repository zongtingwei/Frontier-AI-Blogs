# ByteDance Seed1.5-Embedding：面向通用与推理检索的嵌入模型

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-05-12

ByteDance Seed 团队介绍了 Seed1.5-Embedding 的训练方法：两阶段对比学习、推理密集型检索数据、MoE 架构和 Matryoshka Representation Learning，并通过硬负样本挖掘、假负样本过滤与合成数据优化检索。博客报告该模型在中文和英文 MTEB 任务，以及英文 BRIGHT 推理密集型检索榜单上达到 SOTA；API 当时已在 Volcano Ark 提供。

### 用途

可用于搜索、RAG、推荐、分类和聚类等向量检索系统；MRL 支持 256、512、1024、2048 维表示，以在效果和存储之间取舍。

### 证据与限制

SOTA、领先幅度和效率结论来自团队在 MTEB 与英文 BRIGHT 上的报告；BRIGHT 不是中文榜单，博客未提供完整可复现实验配置或独立评测。

[原文](https://seed.bytedance.com/en/blog/bytedance-s-seed1-5-embedding-model-achieves-sota-in-retrieval-training-details-unveiled)
