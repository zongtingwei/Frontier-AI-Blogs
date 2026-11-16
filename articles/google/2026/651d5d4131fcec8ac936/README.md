# EmbeddingGemma 2：轻量级端侧多模态嵌入模型

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-06

EmbeddingGemma 2 基于 Gemma 4，以 Apache 2.0 许可开放，740M 参数将文本、代码、图像、视频和音频映射到共享空间；纯文本可只用 270M 参数，视觉和音频编码器可选。MRL 支持把 768 维向量截短至最低 128 维、最高减少 6 倍存储，8K 上下文可处理最长 5.5 分钟音频、29 张图或 58 帧视频。官方报告 MTEB Code 从 68.76 升至 78.68，量化后在 Pixel 11 Pro 上纯文本与完整模型最低活动内存约 191MB 和 567MB。

### 用途

可用于离线跨模态搜索、本地代码库索引、媒体片段定位、分类路由，以及与 Gemma 4 组成共享分词器和音频编码器的低内存端侧 RAG。

### 证据与限制

基准和内存数据为官方在特定量化、设备及任务设置下的报告，不能外推到所有硬件与检索场景；Model Garden 可用性当时仍为即将推出。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2)
