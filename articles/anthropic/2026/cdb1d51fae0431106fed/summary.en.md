---
article_id: cdb1d51fae0431106fed
source_content_hash: cf1d988500f3afbb9111be17dee98d60358a60c93820f4073f87a18d4cfd4e6f
source_summary_hash: 2d4316dacd542349a24bf3cc4c57bb6c09f2fb1fb8b971b340b6493b89513e3e
generated_at: '2026-12-22T07:17:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the cheapest, fastest, and most capable small model we’ve ever released
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T07:18:20+00:00'
  input_hash: 518f3df19415502c6d7f3523c4f48c7ee91dfad8775fdabbd0c4bceaacb8c5c3
---

# Claude Haiku 5.5 released: a small, low-cost, fast model with pricing changes

Anthropic announced Claude Haiku 5.5, a small model aimed at high-throughput, cost-sensitive tasks such as summarization, compression, database queries, and classification. The company reports it runs about 75% cheaper on average than Haiku 4.5 (90% cheaper for requests under 100K tokens) and introduces adjustable effort settings for the Haiku line for the first time. Reported benchmarks include OSWorld 2.1 (offline subset) at 72.4%, Terminal-Bench 4.0 at 39.2%, and Humanity's Last Exam (no tools) at 45.9%; alongside the release, Sonnet 5.5 cache read pricing dropped 50% ($0.10 per million tokens), and Max, Ultra, and Team subscribers get monthly API credits.

## Practical use

Helps developers compare Haiku 5.5 against Haiku 4.5, GPT-6 Luna, and Sonnet 5.5 on benchmarks and pricing when choosing models, and understand its fit for sub-agents, customer support, and browser use. It also covers migration details (model name claude-haiku-5-5; deployable on AWS, Google Cloud, Azure).

## Evidence and limitations

Performance figures are Anthropic's self-reported benchmark results, and enterprise feedback (e.g., HubSpot 92.8% score on CRM tasks, 30% latency reduction) comes from early testing and is not independently verified. The post gives no absolute pricing for Haiku 5.5, only relative reductions; its updated tokenizer uses slightly more tokens per task, which cost calculations account for.

[Source](https://www.anthropic.com/claude-haiku-5-5)
