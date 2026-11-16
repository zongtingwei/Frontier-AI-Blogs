# Qwen-Agent：用 8K 模型处理百万 token 文档

[阿里 Qwen 博客索引](../../../../indexes/zh/qwen/README.md) · [按年份浏览](../../../../indexes/zh/qwen/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-06-06

博客介绍了一种基于 8K 上下文模型的 Qwen-Agent，通过分层代理处理最多约 1M token 的文档。Level 1 使用关键词提取和 BM25 检索，Level 2 并行逐块阅读后再检索，Level 3 将 Level 2 封装为工具，通过子问题分解完成多跳推理。博客在 NeedleBench 和 LV-Eval 的 256K 任务上比较 32k-Model、4k-RAG 与 4k-Agent，报告称 4k-Agent 在不同文档长度下总体优于另外两者，并在 1M token 单针压力测试中正常运行。

### 用途

适用于长文档问答、跨段证据检索、多跳问题分解，以及用代理生成和筛选长上下文微调数据；Qwen-Agent 已提供相应 RAG 和代理实现。

### 证据与限制

博客说明 1M token 的测试只是单针压力测试，尚缺乏更可靠的真实应用定量基准。4k-Agent 的优势来自特定模型、检索策略和评测设置，不能推断其在所有长文档任务中都优于原生长上下文模型；后续数据合成和模型训练细节当时尚未公布。

[原文](https://qwenlm.github.io/blog/qwen-agent-2405)
