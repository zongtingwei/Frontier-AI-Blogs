---
article_id: ee502169554502dd95e8
source_content_hash: d6b8526a8cb7c6d95ca29e290947fc1414fba34e6d3060590076ba89eaf07373
generated_at: '2026-12-18T01:57:01+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d6b8526a8cb7c6d95ca2
source_anchor: a new endpoint in the OpenAI API that makes it easy to perform
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:57:01+00:00'
  source_content_hash: d6b8526a8cb7c6d95ca29e290947fc1414fba34e6d3060590076ba89eaf07373
  reading_scope: full_text
---

# OpenAI 推出文本与代码嵌入 API 端点

博客介绍 OpenAI API 新增 /embeddings 端点，发布三族模型：文本相似度（text-similarity-{ada,babbage,curie,davinci}-001）、文本搜索（text-search-{ada,babbage,curie,davinci}-{query,doc}-001）和代码搜索（code-search-{ada,babbage}-{code,text}-001）。嵌入向量将文本或代码映射到高维空间，通过点积（余弦相似度）比较语义相似性，可用于聚类、分类、信息检索和代码搜索。当时官方报告称在 SentEval 线性探针分类、BEIR 搜索评测和 CodeSearchNet 上取得优于此前方法的结果，代码搜索相对提升 20%。

**阅读价值：**读者可了解该端点支持的具体模型族、适用用例（聚类、回归、异常检测、可视化、文档检索、自然语言查代码）以及余弦相似度比较的计算方式，便于评估是否在应用中采用嵌入方案。

**证据与限制：**评测结果为发布时的官方自报基准（SentEval、BEIR、CodeSearchNet），产品与模型名称为当时版本，文中未给出各基准的完整指标细节；客户案例（JetBrains、FineTune、Fabius）数据由使用方报告。

[原文](https://openai.com/index/introducing-text-and-code-embeddings)
