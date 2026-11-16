# DataGemma：用真实统计数据减少大模型幻觉

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-09-12

Google 当时发布 DataGemma，将其称为首批连接 Gemma 与 Data Commons 的开放模型。Data Commons 汇集联合国、世卫组织等机构的公共统计信息；RIG 让 Gemma 2 在生成中主动检索并核查统计数字，RAG 则借 Gemini 1.5 Pro 的长上下文在生成前加入相关资料。官方初步报告称，两种方法提升了模型处理数值事实的准确性，但研究、测试及后续集成仍在进行。

### 用途

研究者和开发者可借助当时提供的模型及 RIG、RAG 快速入门笔记本，测试统计问答中的检索、引证与事实核查流程。

### 证据与限制

结果属于官方早期发现，博客未给出具体评测数值；改善主要涉及数值事实和 Data Commons 覆盖的信息，不能据此认定所有幻觉均已解决。后续集成计划采用分阶段、有限访问方式。

[原文](https://blog.google/innovation-and-ai/products/google-datagemma-ai-llm)
