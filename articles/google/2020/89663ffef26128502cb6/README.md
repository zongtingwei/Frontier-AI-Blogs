# Compressive Transformer与PG-19长程记忆基准

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2020.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2020-02-10

博客同时发布长程记忆模型Compressive Transformer和书籍级语言建模基准PG-19。模型保留TransformerXL式短期激活记忆，再用辅助损失训练神经网络把旧激活压缩为可检索记忆；PG-19收录约2.8万本1919年前出版的Project Gutenberg书籍，几乎不做预处理。官方报告其在不使用额外训练数据的已发表结果中，于WikiText-103和Enwik8达到当时最佳，并在PG-19长文本建模上增益最大。

### 用途

为长上下文语言建模提供数据与压缩记忆基线，也可参考其语音、稀有词和强化学习记忆任务实验。

### 证据与限制

优势是特定基准上的计算建模结果；条件续写虽更连贯，模型并不具备基于现实世界的语言理解，也不能证明跨日至数年的终身推理已实现。

[原文](https://deepmind.google/blog/a-new-model-and-dataset-for-long-range-memory)
