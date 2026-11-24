# EmbeddingGemma 模型卡：300M 参数多语言文本嵌入模型报告

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 HTML](files/73108ff850bc8c003c6774718d76360e73e3e25f205e4b0e30ae6cab4e69a5e5.html?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：Updated 25 September 2025

报告介绍 Google DeepMind 的 EmbeddingGemma，一个 300M 参数的开源文本嵌入模型，基于 Gemma 3（T5Gemma 初始化）构建，面向搜索与检索类任务，包括分类、聚类和语义相似度搜索。输入为文本，最大上下文长度 2K，输出 768 维向量，可通过 Matryoshka Representation Learning（MRL）截断为 512、256 或 128 维并重新归一化。训练数据约 3200 亿 token，涵盖 100 多种语言的网页文档、代码与技术文档，以及针对检索、分类、情感分析等任务的合成数据；数据经 CSAM 过滤、敏感信息过滤与质量/安全筛选。训练使用 TPUv5e 硬件及 JAX 和 ML Pathways。评测覆盖 MTEB 多语言 v2、英语 v2 与代码 v1：全精度 768 维下多语言 Mean (Task) 为 61.15，英语为 69.67，代码为 68.76；截断到 128 维时多语言降至 58.23。报告还提供 QAT 量化检查点（如 Q4_0 768d 多语言 60.62），显示量化后性能下降有限。模型支持按用例前置 prompt（如 task: search result | query:）以优化查询或文档嵌入。

### 用途

用于在移动端或资源受限环境部署轻量文本嵌入模型；可参考报告选择嵌入维度与量化配置的精度-效率权衡，以及按用例套用官方 prompt 模板来优化检索、问答、分类等任务的嵌入质量。

### 证据与限制

报告指出训练数据的偏差与覆盖范围会限制模型能力，模型可能难以理解微妙语义、讽刺或比喻语言。MTEB 分数为官方基准结果，不代表实际业务场景效果；提供标题的文档 prompt 需手动格式化，且可能改善性能也可能不适用。

[原文](https://ai.google.dev/gemma/docs/embeddinggemma/model_card)
