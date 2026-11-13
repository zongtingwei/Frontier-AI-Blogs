---
article_id: aa0466963d7a78244dec
source_content_hash: 9c283a7a7b33a2006cb7136f52f8d405e5fcacb9efb2b53bb9432eebb8f2e1c4
generated_at: '2026-11-13T07:45:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 6c65d6c471e201
source_anchor: replaces five separate models for text search, text similarity, and
  code search
validation: schema, Chinese text, exact source anchor, source version
---

# 全新升级的嵌入模型

文章介绍 text-embedding-ada-002，以单一模型整合此前文本搜索、文本相似度和代码搜索的五种模型。官方报告其搜索与句子相似度表现优于旧模型，文本分类表现相当；上下文长度从2048增至8192，向量维度降至1536，相比旧 Davinci 模型价格降低99.8%，旨在简化接入并降低长文档及向量数据库应用成本。

**阅读价值：**可用于理解统一嵌入表示如何简化检索系统，以及上下文长度、向量维度和价格对工程选型的影响。

**证据与限制：**该模型在 SentEval 线性探测分类基准上未超过 text-similarity-davinci-001；性能与价格均为当时报告，具体分类任务仍需比较验证。

[原文](https://openai.com/index/new-and-improved-embedding-model)
