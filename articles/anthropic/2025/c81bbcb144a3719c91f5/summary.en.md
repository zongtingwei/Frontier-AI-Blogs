---
article_id: c81bbcb144a3719c91f5
source_content_hash: 93bc67b5d8ceb387f8d80134528be56a8d644c3c1ca2c4439071410893e602d3
source_summary_hash: fdb5cd7f846684e3e1f6bdfd02d2210f054a28bc3e8ba3e66f565aa9fe64fcfb
generated_at: '2026-11-13T10:49:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Instead of loading all tool definitions upfront, the Tool Search Tool
  discovers tools on-demand.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:17+00:00'
  input_hash: c38759b35ba3dd3a2160f19540d3ac35142aa3de4d6ad423d4973515683fa715
---

# Introducing advanced tool use on the Claude Developer Platform

The article introduces three beta features: Tool Search Tool for on-demand tool discovery and loading, Programmatic Tool Calling for orchestrating calls in code and filtering intermediate results, and Tool Use Examples for supplementing parameter conventions with examples. Officially reported figures: programmatic calling cut average token usage by 37% in specific complex research tasks, and examples raised accuracy from 72% to 90% in internal tests on complex parameter handling. Adoption is recommended incrementally based on the dominant bottleneck: context usage, orchestration complexity, or parameter errors.

## Practical use

Concrete architectural guidance for multi-tool agents: lazy loading for large tool libraries, code-based aggregation for heavy intermediate data, and a few representative examples for complex parameters.

## Evidence and limitations

Performance figures come from official internal tests or specific examples and do not generalize to arbitrary tool libraries; search and code execution add steps and examples consume tokens, so small tool sets and simple queries may not benefit.

[Source](https://www.anthropic.com/research/advanced-tool-use)
