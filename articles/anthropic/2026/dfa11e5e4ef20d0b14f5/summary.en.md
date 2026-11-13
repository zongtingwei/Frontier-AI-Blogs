---
article_id: dfa11e5e4ef20d0b14f5
source_content_hash: 4aa9f7854e64c02e5098a20c3ff6c96a776920bbbfc05aeca1e4ccfd22fe7a24
source_summary_hash: 60557b9e9c7b6b389e4ae7cf2190f592197c94db1cd90a3a29dd9d0eafcce248
generated_at: '2026-11-13T10:45:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: They developed a proprietary ontology that maps financial concepts
  to precise definitions and formulas,
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:07+00:00'
  input_hash: 73f3f48758e3086000823314d26d57882cf71fc3126d7b15e6b3a390e1de2f6f
---

# How Kepler built verifiable AI for financial services with Claude

The article describes how Kepler separates Claude's question understanding and multi-step planning from deterministic retrieval, financial formula computation, and source tracking, letting analysts trace results to specific line items in source documents. The team constrains the workflow with a financial ontology, permission controls, and staged evaluation, using Opus 4.7 for complex reasoning and Sonnet 4.6 for restricted high-throughput tasks at the time. The company reports 94% accuracy for its proprietary model on tasks like financial label mapping, and runs thousands of case checks after every prompt or model change.

## Practical use

Offers a modular design reference for audit-required document analysis: let the model interpret the question, let dedicated engines retrieve and compute, and preserve result provenance from the start.

## Evidence and limitations

Accuracy figures and model comparisons are company-reported, without disclosed full test sets or comparison conditions. Deterministic execution and source traceability do not automatically guarantee correct inputs, definitions, or reasoning, and healthcare and legal extensions are only application concepts.

[Source](https://claude.com/resources/articles/how-kepler-built-verifiable-ai-for-financial-services-with-claude)
