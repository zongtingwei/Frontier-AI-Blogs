---
article_id: 4307222bc7e5f2e47115
source_content_hash: 011bbfff95c2d3f74f5e629979fc91c2cabd4b237a807d175f56c2e511bc18f5
source_summary_hash: a1dcba0330ad3f9b342306121f69687f76c03404d3ee1627e5d5665fea4aca8f
generated_at: '2026-11-16T06:35:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We did not deliberately train Sonnet 5 on cybersecurity tasks
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:37:32+00:00'
  input_hash: 45357e5705553200d670a32102adccfd0cc24ff46e50f2f9b4790e76ed1496fe
---

# Introducing Claude Sonnet 5

Anthropic announced Claude Sonnet 5, positioned as its most agentic Sonnet model, capable of making plans, using tools such as a browser and terminal, and running autonomously, with performance near Opus 4.8 at a lower price. The company reports notable improvements over the previous Sonnet 4.6 in reasoning, tool use, coding, and knowledge work, better refusal of malicious requests and resistance to prompt-injection hijacking in agentic safety evaluations, and lower hallucination and sycophancy rates; in behavioral audits its misalignment rate was below Sonnet 4.6 but above Opus 4.8 and Claude Mythos Preview. The model was not deliberately trained on cybersecurity tasks, performs notably worse than Opus 4.8 and Mythos 5 on dangerous cyber-skill evaluations such as developing exploits, and ships with real-time cybersecurity protections enabled by default. Pricing at launch is $2 per million input tokens and $10 per million output tokens, confirmed as permanent in an August 10, 2026 update.

## Practical use

Helps developers understand Sonnet 5's capabilities relative to Sonnet 4.6 and Opus 4.8, its safety evaluation results, pricing and availability across plans, and how to use effort levels to trade off cost versus performance.

## Evidence and limitations

Performance and safety conclusions come from Anthropic's self-reported evaluations and system card, and benchmark scores can change with evaluation methodology (the blog once corrected a BrowseComp chart over methodology issues); pricing and feature descriptions reflect the situation at publication.

[Source](https://www.anthropic.com/news/claude-sonnet-5)
