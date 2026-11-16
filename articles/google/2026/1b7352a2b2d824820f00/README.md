# Gemma 4 多词元预测草稿模型通过推测解码加速推理

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-05

博客介绍 Gemma 4 的多词元预测草稿模型：轻量模型先预测多个词元，目标模型再并行验证，草稿模型复用目标模型的激活与 KV 缓存，减少重复计算。官方报告在所测硬件和推理框架上最高加速3倍，并称输出质量不降；其中26B混合专家模型在 Apple Silicon 上以4至8的批量处理请求时，最高约加速2.2倍。草稿模型当时按 Apache 2.0 许可发布，覆盖工作站和端侧模型。

### 用途

可作为部署本地编码助手、语音交互或多步智能体时降低生成延迟的技术参考，重点评估配套草稿模型、推理框架和批量大小。

### 证据与限制

最高加速比来自官方测试，受硬件、模型及批量配置影响，不代表所有请求的端到端加速；正文未完整列出测试条件，也未提供电池续航改善的量化结果。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/multi-token-prediction-gemma-4)
