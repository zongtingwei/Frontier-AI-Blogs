# PacBio Revio集成DeepConsensus，提升基因组测序数据处理能力

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-10-26

博客介绍PacBio将Google Health的DeepConsensus直接集成到Revio测序系统，用于改善基因组组装和遗传变异识别。该方法改造主要用于语言理解的Transformer，处理以荧光编码DNA序列的PacBio数据，降低复杂背景中的测序噪声影响。官方报告，早期研究展示测序错误减少42%；随后一年合作将运行速度提升至初始版本的500倍以上，并进一步将错误降幅提高至59%。

### 用途

为长读长测序研究提供模型与仪器整合的案例，可用于了解深度学习如何改善序列质量，以及研究原型走向仪器内运行时的速度优化。

### 证据与限制

速度和错误降幅来自官方报告，博客未详列测试数据、硬件条件或错误率比较基准。测序质量与变异识别的改进不等于已证明临床诊断获益或治疗效果。

[原文](https://blog.google/innovation-and-ai/products/a-new-genome-sequencing-tool-powered-with-our-technology)
