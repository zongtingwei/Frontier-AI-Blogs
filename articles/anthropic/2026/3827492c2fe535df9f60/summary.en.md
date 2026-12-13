---
article_id: 3827492c2fe535df9f60
source_content_hash: 022407817c4924a60fd2a3f36972ee1b85a27a86e6ff9c03061bcb3798ca5c8a
source_summary_hash: deeeb459d671e7d3eb0541719f22d3e142ac51255b53a2ff16029f8e51edcd61
generated_at: '2026-12-13T12:40:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: enterprise customers have seen larger carts and more efficient seller
  operations
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:08+00:00'
  input_hash: f0758801ed5cf5d975400bf2d7d0da7e67b08cb3b6c66fcd1d2bb64794f24293
---

# A guide to the anatomy of effective commerce agents

The article describes Anthropic's hands-on experience building Claude-based commerce agents with retail, travel, and telecom teams. Architecturally, it recommends a single agent loop augmented with skills and tools instead of domain-split subagents to avoid state loss and added latency; tools should wrap existing enterprise systems and return only the fields the model needs, with UI components delivered via presentation tools. Performance relies on parallel tool calls, eager dispatch, prompt caching (example deployments achieved 90–99% cache hit rates), and tiered memory. For safety, the model may only stage changes, while monetary actions such as payments and price changes are enforced for approval by code-level harnesses.

## Practical use

Useful for engineers building consumer- or merchant-side agents: it offers decision rules for allocating content between system prompts and skills (based on traffic frequency), cache-prefix organization, snapshot-based evaluation methods, and CI evaluation gates for multi-team collaboration, plus an official reference implementation repo with retail and travel examples.

## Evidence and limitations

The content is based on Anthropic's deployments with enterprise customers and its internal evaluations (e.g., 13% higher recall from asynchronous memory extraction and 90–99% cache hit rates are all company-reported figures), not third-party controlled experiments. Results vary with traffic distribution, model versions, and business contexts, so specific numbers are not universally applicable.

[Source](https://claude.com/resources/articles/the-anatomy-of-effective-commerce-agents)
