# DataGemma：用 Data Commons 真实数据减少 LLM 幻觉

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-09-12

博客介绍 DataGemma，为 2024 年发布的首批开源模型，将 Gemma 2 与 Google Data Commons 知识图谱（含超 2400 亿数据点，来源包括 UN、WHO、CDC 等）连接，以降低幻觉。方法包括 RIG（检索交错生成，识别统计陈述并从 Data Commons 取数核对）和 RAG（利用 Gemini 1.5 Pro 长上下文在生成前检索相关背景）。官方报告初步结果显示处理数字事实的准确性有所提升。

### 用途

帮助研究者与开发者了解用公开统计数据锚定 LLM 输出的两种具体技术路线，可作为构建事实核查型应用的参考方案。

### 证据与限制

结果为官方自报的初步发现，博客未给出具体量化指标；截至 2026 年 12 月，托管端点与 Colab 笔记本已退役，官方建议改用 Data Commons MCP Server。

[原文](https://blog.google/innovation-and-ai/products/google-datagemma-ai-llm)
