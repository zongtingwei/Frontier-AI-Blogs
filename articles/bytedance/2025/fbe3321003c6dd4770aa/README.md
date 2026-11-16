# Seed-Thinking-v1.5推理模型技术报告

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-04-14

ByteDance Seed公布Seed-Thinking-v1.5技术报告，介绍数据处理、双轨奖励模型、SFT与强化学习、HybridFlow、流式推理系统和三层并行架构。博客称该MoE模型总参数200B、激活参数20B，并报告AIME 2024、Codeforces、GPQA和人工评测结果以及相对DeepSeek R1的单位推理成本比较。

### 用途

可用于了解大规模推理模型如何分别处理可验证与不可验证任务、构造BeyondAIME数据、设计奖励校验器，以及支持20B激活参数MoE训练的系统方案。

### 证据与限制

性能、成本和训练稳定性数字均为博客引用的团队报告或评测结果；人工评测和成本比较依赖具体设置，不能直接视为普遍结论。API和BeyondAIME发布时间按当时公告理解。

[原文](https://seed.bytedance.com/en/blog/bytedance-s-latest-thinking-model-seed-thinking-v1-5-technical-details-disclosed)
