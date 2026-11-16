# 谷歌用 AI 追踪和预测热带气旋：实验模型与 Weather Lab 平台

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-08-04

Google DeepMind 与 Google Research 推出实验性气旋预测模型，不同于在超级计算机上模拟大气物理的传统模型，它以单步概率模型生成50个可能结果，在气旋路径、大小和强度预测上速度更快。据初步内部评估，该模型在路径和强度上达到最先进水平；曾提前近七天预测到印度洋气旋 Jude 和 Ivone 的路径。预测数据通过 Weather Lab 平台向美国国家飓风中心（NHC）等专家开放，并针对气旋生成前情形开发了 expert mode。

### 用途

了解 AI 气旋预测的训练方法（通用天气数据加稀疏气旋数据）、概率式单步生成设计，以及与预报员协作迭代产品功能的流程。

### 证据与限制

准确性结论来自初步内部评估，模型为实验性质，博客未提供与业务预报对比的完整验证结果；预测气旋生成属于概率性探索，非确定性预报。

[原文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/weather-lab-ai-cyclone-prediction-tracking)
