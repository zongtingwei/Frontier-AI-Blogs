# 上下文检索：为文本分块补充背景以改善 RAG

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-09-19

文章提出 Contextual Retrieval：先由模型结合整篇文档，为每个分块生成通常50至100个 token 的专属背景，再建立向量与 BM25 索引，以缓解切块后的语境缺失。官方实验以1减 recall@20 衡量检索失败率，结合两种上下文索引后由5.7%降至2.9%，再加入重排序降至1.9%；文章同时讨论提示缓存、分块方式及成本与延迟的权衡。

### 用途

为知识库 RAG 提供可复用的预处理方案与消融比较思路，适合检查公司、时间或术语指代缺失导致的检索失败。

### 证据与限制

数字是特定数据域、嵌入配置与前20条检索设置下的结果，不等同于最终回答准确率提升；分块、提示、重排序数量和实际成本仍需在目标场景评测。

[原文](https://www.anthropic.com/research/contextual-retrieval)
