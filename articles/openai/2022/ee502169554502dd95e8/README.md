# OpenAI 推出文本与代码嵌入 API 端点

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-01-25

博客介绍 OpenAI API 新增 /embeddings 端点，发布三族模型：文本相似度（text-similarity-{ada,babbage,curie,davinci}-001）、文本搜索（text-search-{ada,babbage,curie,davinci}-{query,doc}-001）和代码搜索（code-search-{ada,babbage}-{code,text}-001）。嵌入向量将文本或代码映射到高维空间，通过点积（余弦相似度）比较语义相似性，可用于聚类、分类、信息检索和代码搜索。当时官方报告称在 SentEval 线性探针分类、BEIR 搜索评测和 CodeSearchNet 上取得优于此前方法的结果，代码搜索相对提升 20%。

### 用途

读者可了解该端点支持的具体模型族、适用用例（聚类、回归、异常检测、可视化、文档检索、自然语言查代码）以及余弦相似度比较的计算方式，便于评估是否在应用中采用嵌入方案。

### 证据与限制

评测结果为发布时的官方自报基准（SentEval、BEIR、CodeSearchNet），产品与模型名称为当时版本，文中未给出各基准的完整指标细节；客户案例（JetBrains、FineTune、Fabius）数据由使用方报告。

[原文](https://openai.com/index/introducing-text-and-code-embeddings)
