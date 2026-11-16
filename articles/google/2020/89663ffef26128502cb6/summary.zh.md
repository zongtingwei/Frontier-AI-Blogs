---
article_id: 89663ffef26128502cb6
source_content_hash: e1b9768803f7d1acdfdeb0943da436552e97397305252b0d5a5f59230c6ba30d
generated_at: '2026-11-16T11:12:01+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: e1b9768803f7d1acdfde
source_anchor: the Compressive Transformer instead compacts them into a compressed
  memory
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:00+00:00'
  source_content_hash: e1b9768803f7d1acdfdeb0943da436552e97397305252b0d5a5f59230c6ba30d
  reading_scope: full_text
---

# Compressive Transformer与PG-19长程记忆基准

博客同时发布长程记忆模型Compressive Transformer和书籍级语言建模基准PG-19。模型保留TransformerXL式短期激活记忆，再用辅助损失训练神经网络把旧激活压缩为可检索记忆；PG-19收录约2.8万本1919年前出版的Project Gutenberg书籍，几乎不做预处理。官方报告其在不使用额外训练数据的已发表结果中，于WikiText-103和Enwik8达到当时最佳，并在PG-19长文本建模上增益最大。

**阅读价值：**为长上下文语言建模提供数据与压缩记忆基线，也可参考其语音、稀有词和强化学习记忆任务实验。

**证据与限制：**优势是特定基准上的计算建模结果；条件续写虽更连贯，模型并不具备基于现实世界的语言理解，也不能证明跨日至数年的终身推理已实现。

[原文](https://deepmind.google/blog/a-new-model-and-dataset-for-long-range-memory)
