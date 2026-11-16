# EmbeddingGemma 2 模型卡：740M 多模态嵌入模型

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 HTML](files/f747a96a583b0ce2776edf421718d07b38fc73cfdd234639de5bb3682c22a808.html?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：Updated 6 October 2026

报告介绍 Google DeepMind 的开源多模态嵌入模型 EmbeddingGemma 2，总参数 740M，由 270M 文本主干（130M transformer + 140M embedder）、170M 视觉编码器和 300M 音频编码器组成，可将文本（含代码）、图像、视频和音频统一映射到 768 维共享向量空间，支持 100+ 语言和 8192 token 上下文。模型原生支持 Matryoshka 表示学习，可截断到 512d、256d、128d：768d 全精度下 MTEB 多语言 v2 得分 61.36、MTEB code v1 得 78.68（较前代 68.76 提升约 14%）、MIEB lite 65.67、MMEB v2 视频 Hit@1 50.67、MSEB 检索 MRR@10 69.54；截断到 256d 质量损失很小，128d 多模态质量明显下降（MMEB v2 从 59.01 降至 45.65）。报告还给出任务指令前缀（非对称检索与对称分类等两类用法）、按需加载编码器（纯文本仅需 270M）、多模态交错输入（图像默认 280 token/张、视频 140 token/帧、音频 25 token/秒）及数值精度建议（须用 bfloat16 或 float32，float16 会产生 NaN 或静默退化）。模型为预训练嵌入模型，无后训练安全对齐，安全依赖数据过滤，下游应用层防护由部署方负责。

### 用途

可用于在消费级设备上部署多模态语义搜索、RAG、分类、聚类和相似度计算；报告中的截断基准表帮助按存储预算选择向量维度，编码器按需加载和精度配置指引可直接降低部署内存与出错风险。

### 证据与限制

基准结果均为全精度 checkpoint 在官方基准上的得分，实际工作负载质量可能不同；128d 截断对多模态任务退化明显，报告建议先在自有数据上验证；各语言表现不均衡，省略任务前缀会降低嵌入质量；模型不做输出级内容审核，应用层安全与公平性测试需部署方自行实现。

[原文](https://ai.google.dev/gemma/docs/embeddinggemma/model_card_2)
