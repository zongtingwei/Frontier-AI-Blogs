# Claude 推出 100K 上下文窗口

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-05-11

文章介绍 Claude 当时将上下文窗口从 9K 扩展至 100K tokens，约合 7.5 万词，用于长文档分析、跨段落问答和较长对话。官方演示称，在约 72K tokens 的《了不起的盖茨比》中改动一行后，Claude-Instant 用 22 秒识别出变化。文章还列举播客转录总结、开发文档检索和代码分析等应用，并宣布当时已通过 API 提供。

### 用途

为长文本应用提供设计参考，可将多份文档放入同一上下文，测试跨文档综合、信息定位和摘要任务。

### 证据与限制

单次找改动演示不代表复杂长文本推理的普遍准确率；优于向量检索的说法未附系统比较，播客案例处理的是转录文本。

[原文](https://www.anthropic.com/news/100k-context-windows)
