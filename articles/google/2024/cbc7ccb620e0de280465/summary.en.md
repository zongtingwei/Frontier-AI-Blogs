---
article_id: cbc7ccb620e0de280465
source_content_hash: 70c2c3c9b0312c59bcecff8742b7fd89cfc1131a011a4ac63fb30eeea1a354e1
source_summary_hash: b8fcfd3084949b5663358d29d19d0296038f762edb506c27a5277befd18d7791
generated_at: '2026-12-10T07:41:01+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the first open models designed to connect LLMs with extensive real-world
  data
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-10T07:41:44+00:00'
  input_hash: 45a05837e1b5aad32fff81b0bdd90759a6c01d7dbec8f349f3fa85034292497b
---

# DataGemma: Using real-world data to address AI hallucinations

DataGemma, released in 2024, comprises the first open models designed to connect LLMs with extensive real-world data, linking Gemma 2 to Google's Data Commons knowledge graph, which contains over 240 billion data points from sources including the UN, WHO, and CDC, in order to reduce hallucinations. It uses two methods: RIG (retrieval-interleaved generation, which identifies statistical claims and verifies them against Data Commons) and RAG (retrieving relevant context before generation using Gemini 1.5 Pro's long context). Officially reported preliminary results indicate improved accuracy on numerical facts.

## Practical use

Helps researchers and developers understand two concrete approaches to grounding LLM outputs in public statistical data, serving as a reference for building fact-checking applications.

## Evidence and limitations

The results are preliminary, officially self-reported findings, and the blog provides no specific quantitative metrics. As of December 2026, the hosted endpoint and Colab notebooks have been retired, with Google recommending the Data Commons MCP Server instead.

[Source](https://blog.google/innovation-and-ai/products/google-datagemma-ai-llm)
