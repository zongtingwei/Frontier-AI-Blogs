---
article_id: b852890527f356530b6c
source_content_hash: d15f27dd537a75e3a4af4ee9e29a5f702d75814a977aa0fbc49d24fcc9499bc3
generated_at: '2026-12-13T12:38:09+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d15f27dd537a75e3a4af
source_anchor: reduce the number of failed retrievals by 49% and, when combined with
  reranking, by 67%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:38:09+00:00'
  source_content_hash: d15f27dd537a75e3a4af4ee9e29a5f702d75814a977aa0fbc49d24fcc9499bc3
  reading_scope: full_text
---

# Contextual Retrieval：用块级上下文提升 RAG 检索准确率

博客介绍 Anthropic 提出的 Contextual Retrieval 方法：在嵌入和 BM25 索引前，用 Claude 3 Haiku 为每个文本块生成 50-100 token 的块级说明上下文并前置拼接，解决传统 RAG 分块丢失上下文的问题。实验（代码库、小说、ArXiv、科学论文等数据集，top-20 检索，指标为 1 减 recall@20）显示：Contextual Embeddings 将检索失败率从 5.7% 降到 3.7%（降 35%），结合 Contextual BM25 降到 2.9%（降 49%），再加 Cohere 重排序后降到 1.9%（降 67%）。

**阅读价值：**为构建 RAG 系统的开发者提供可复现的检索优化方案：块上下文生成流程、嵌入与 BM25 混合检索加 rank fusion、重排序步骤，以及块大小、嵌入模型选择（Gemini、Voyage 表现较好）、注入块数（top-20 优于 5 或 10）等实现建议；并给出 prompt caching 下的成本估算（每百万文档 token 约 1.02 美元）和官方 cookbook 代码入口。

**证据与限制：**数据来自 Anthropic 自报实验，覆盖特定知识域和嵌入配置（如 Gemini Text 004），不同领域和模型的效果可能不同；重排序会引入额外延迟与成本，需按场景权衡；文中对比的摘要索引等替代方法结论限于其评测条件；费用数字基于当时假设的块与文档 token 规模，实际成本会随定价变化。

[原文](https://www.anthropic.com/research/contextual-retrieval)
