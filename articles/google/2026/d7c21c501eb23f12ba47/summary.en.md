---
article_id: d7c21c501eb23f12ba47
source_content_hash: ad71afeeeaf97c20de3443ab619038f978f29219229f61393f9e538f494c8258
source_summary_hash: d0dea22b297ab8d83ed008c9c8d6c14b5a371a3d7708d2163b61d01a687a48ed
generated_at: '2026-11-18T03:11:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: with speed and efficiency for everyday coding and agentic workflows
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-18T03:12:07+00:00'
  input_hash: 773406d559a6475d3d60bdc37a4ddf59ed4fdbb0f4e99a027eec559006ca5dc5
---

# Introducing Gemini 4 Hydrogen

Google's blog introduces Gemini 4 Hydrogen, positioned as a fast execution-focused model that complements the deep-reasoning Gemini 4 Carbon and Argon, usable standalone or as an execution engine in multi-model workflows. The blog reports a score of 51 on the Artificial Analysis Intelligence Index at the default high thinking level (54 at xhigh), and uniform pricing of $1.50 per million input tokens and $7.50 per million output tokens within a 1M-token context window. The accompanying Google Antigravity Orchestrator can dynamically switch between Carbon and Hydrogen within a session, achieving near-Carbon success rates on Terminal-Bench 4.0 while consuming 24% less quota on average and running 19% faster; compared with Gemini 3.8 Flash, the blog claims 2.5x faster task completion, more than triple the Terminal-Bench 4.1 score (57% vs 18.2%), and over 5x fewer fabricated statements.

## Practical use

Readers can learn Hydrogen's benchmark results, pricing, four thinking levels (low/medium/high/xhigh), and availability channels (AI Studio, Gemini API, Gemini app, Search, Antigravity, etc.) at the time of the blog post, plus the design rationale for the multi-model collaboration Orchestrator, useful for comparing and selecting among the model tiers as they stood then.

## Evidence and limitations

All performance, safety, and cost figures are Google's own reported results or benchmarks it cites, not independently reproduced; partner-reported 2x–2.8x speedups come from early testing. The post is a product announcement reflecting information at publication time and does not represent the model's current availability.

[Source](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen)
