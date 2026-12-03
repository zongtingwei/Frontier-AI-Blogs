---
article_id: b8af8104c423c106c246
source_content_hash: a104841ab52669a0c243090ac7b8497de9caace1adad627524e329695a941edd
source_summary_hash: d45ff79fc75a7bdd7e71a139664cdd7d5f5cf46fbbdd48533bc0b494134e689b
generated_at: '2026-12-03T01:54:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'Pricing remains the same as Opus 4.6: $5 per million input tokens
  and $25 per million output tokens.'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:55:43+00:00'
  input_hash: 14ecea4a4aff1bae518f4f9776e2e52d8a8482df0afe6f0d6416d22d51e1cabc
---

# Introducing Claude Opus 4.7

Anthropic announced Claude Opus 4.7, which improves over Opus 4.6 in complex software engineering, instruction following, high-resolution images (up to 2,576 pixels on the long edge), and filesystem memory, with leading results on the Finance Agent and GDPval-AA benchmarks. Pricing is unchanged at $5 per million input tokens and $25 per million output tokens, but a new tokenizer may consume about 1.0–1.35x more tokens for the same input, and output increases at high effort. The release also adds an xhigh effort tier, an API task budget public beta, /ultrareview and auto mode in Claude Code, and safeguards that automatically detect and block high-risk cybersecurity uses.

## Practical use

Readers can assess token-cost changes and migration considerations before upgrading or choosing a model; developers can use the effort tiers, task budgets, and migration guide to adjust prompts and tooling, and should retune prompts that relied on the older model's more lenient interpretation, given the more literal instruction following.

## Evidence and limitations

Benchmark results, internal testing, and early user feedback are Anthropic self-reported, and the company recommends measuring differences with real traffic; the cybersecurity capability comparison with Mythos Preview is stated without specific evaluation numbers.

[Source](https://www.anthropic.com/news/claude-opus-4-7)
