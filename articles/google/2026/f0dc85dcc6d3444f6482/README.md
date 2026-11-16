# 全球首次对专有前沿模型进行双盲 AI 评测

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-27

Google DeepMind 介绍了据称是全球首次对专有前沿级 AI 模型的双盲评测：与新加坡 AI 安全研究院、OpenMined、AVERI 和 MLCommons 合作，在 Google Cloud 机密计算（Confidential Space）的密码学隔离环境中，用一个 Gemini Flash Lite 模型对机密基准进行测试。评测者无法查看模型权重，Google 也无法查看评测方的测试提示词，从而防止基准污染、避免以往“交出提示词或交出权重”的两难。

### 用途

模型评测与 AI 治理工作者可了解用机密计算实现双盲外部评测的具体方法，为独立机构在不泄露数据主权或知识产权的前提下测试模型提供参考方案。

### 证据与限制

这是试点项目，被测对象仅为一个 Gemini Flash Lite 模型；博客未在正文给出具体评测分数，方法与结果需参考其技术报告，结论不代表对所有模型的普适验证。

[原文](https://deepmind.google/blog/piloting-the-worlds-first-double-blind-ai-evaluations)
