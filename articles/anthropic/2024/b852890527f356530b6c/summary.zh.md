---
article_id: b852890527f356530b6c
source_content_hash: 985d7355b01afd9754f234c2e19d31abb44c4ae96ce0798ee39f60cb5f5e2734
generated_at: '2026-11-13T07:36:38+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ce0501fb0e72f7
source_anchor: Contextual Retrieval solves this problem by prepending chunk-specific
  explanatory context to each chunk before embedding
validation: schema, Chinese text, exact source anchor, source version
---

# 上下文检索：为文本分块补充背景以改善 RAG

文章提出 Contextual Retrieval：先由模型结合整篇文档，为每个分块生成通常50至100个 token 的专属背景，再建立向量与 BM25 索引，以缓解切块后的语境缺失。官方实验以1减 recall@20 衡量检索失败率，结合两种上下文索引后由5.7%降至2.9%，再加入重排序降至1.9%；文章同时讨论提示缓存、分块方式及成本与延迟的权衡。

**阅读价值：**为知识库 RAG 提供可复用的预处理方案与消融比较思路，适合检查公司、时间或术语指代缺失导致的检索失败。

**证据与限制：**数字是特定数据域、嵌入配置与前20条检索设置下的结果，不等同于最终回答准确率提升；分块、提示、重排序数量和实际成本仍需在目标场景评测。

[原文](https://www.anthropic.com/research/contextual-retrieval)
