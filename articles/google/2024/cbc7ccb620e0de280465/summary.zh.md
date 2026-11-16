---
article_id: cbc7ccb620e0de280465
source_content_hash: 56ad90e202fb0b96d7e25c7dd3e6d19333ba1c76fce116ce974023eb91387ce3
generated_at: '2026-11-16T11:14:08+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 56ad90e202fb0b96d7e2
source_anchor: helping reduce hallucination by anchoring LLMs in real-world statistical
  information
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:14:07+00:00'
  source_content_hash: 56ad90e202fb0b96d7e25c7dd3e6d19333ba1c76fce116ce974023eb91387ce3
  reading_scope: full_text
---

# DataGemma：用真实统计数据减少大模型幻觉

Google 当时发布 DataGemma，将其称为首批连接 Gemma 与 Data Commons 的开放模型。Data Commons 汇集联合国、世卫组织等机构的公共统计信息；RIG 让 Gemma 2 在生成中主动检索并核查统计数字，RAG 则借 Gemini 1.5 Pro 的长上下文在生成前加入相关资料。官方初步报告称，两种方法提升了模型处理数值事实的准确性，但研究、测试及后续集成仍在进行。

**阅读价值：**研究者和开发者可借助当时提供的模型及 RIG、RAG 快速入门笔记本，测试统计问答中的检索、引证与事实核查流程。

**证据与限制：**结果属于官方早期发现，博客未给出具体评测数值；改善主要涉及数值事实和 Data Commons 覆盖的信息，不能据此认定所有幻觉均已解决。后续集成计划采用分阶段、有限访问方式。

[原文](https://blog.google/innovation-and-ai/products/google-datagemma-ai-llm)
