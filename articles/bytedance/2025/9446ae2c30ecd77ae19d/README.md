# 豆包文生图技术报告发布：Seedream 2.0 数据、预训练与 RLHF 全流程

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-03-12

豆包（Seed）团队于2025年3月首次公开 Seedream 2.0 文生图模型的技术报告。该模型2024年12月上线豆包 APP 和即梦，报告介绍四维数据架构、基于 LLM 的双语对齐、LLM 与 ByT5 双模态编码融合用于文本渲染、Scaling RoPE，以及包含三个专用奖励模型的 RLHF 后训练流程。中文任务中生成与渲染文本可用率达78%、完全正确率63%。

### 用途

可了解双语（中英）文生图模型的数据构建、预训练与 RLHF 实现细节，供图像生成模型研发与数据工程参考。

### 证据与限制

各项指标为团队自建 Bench-240 及自报评测结果，与其他模型的对比属当时报告数据，非第三方独立验证。

[原文](https://seed.bytedance.com/en/blog/doubao-text-to-image-technical-report-released-full-disclosure-of-data-processing-pre-training-and-rlhf-workflow)
