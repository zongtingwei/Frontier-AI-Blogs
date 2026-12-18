# EmbeddingGemma for Biomedicine 本地多模态检索模型

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-17

博客介绍这一开放轻量模型基于 Gemma 4，将医学影像、临床文本和单细胞基因表达映射到共享768维空间，支持本地检索、分类、聚类及与 MedGemma 2 配合的 RAG。文本与图文编码器分别为2.70亿和4.40亿参数，支持8192 token；官方模型卡称其在33项主要基准中32项优于基线，合成纵向病历问答使用前五条检索记录达95.0%，接近直接提供全部相关记录的97.4%。

### 用途

适合医疗 AI 开发者在院内服务器、工作站或离线设备上构建隐私数据检索、相似病例搜索和可追溯 RAG，并可利用多种开源部署工具及示例。

### 证据与限制

基准结果和 RAG 提升均来自官方模型卡及合成问答评测，不等于湿实验、临床有效性或患者结局验证；四个演示仅作说明，并非完成或获批产品，实际部署仍受使用条款和本地任务验证约束。

[原文](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed)
