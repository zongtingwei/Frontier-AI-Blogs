# Claude Haiku 5.5 released: a small, low-cost, fast model with pricing changes

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-07

Anthropic announced Claude Haiku 5.5, a small model aimed at high-throughput, cost-sensitive tasks such as summarization, compression, database queries, and classification. The company reports it runs about 75% cheaper on average than Haiku 4.5 (90% cheaper for requests under 100K tokens) and introduces adjustable effort settings for the Haiku line for the first time. Reported benchmarks include OSWorld 2.1 (offline subset) at 72.4%, Terminal-Bench 4.0 at 39.2%, and Humanity's Last Exam (no tools) at 45.9%; alongside the release, Sonnet 5.5 cache read pricing dropped 50% ($0.10 per million tokens), and Max, Ultra, and Team subscribers get monthly API credits.

## Practical use

Helps developers compare Haiku 5.5 against Haiku 4.5, GPT-6 Luna, and Sonnet 5.5 on benchmarks and pricing when choosing models, and understand its fit for sub-agents, customer support, and browser use. It also covers migration details (model name claude-haiku-5-5; deployable on AWS, Google Cloud, Azure).

## Evidence and limitations

Performance figures are Anthropic's self-reported benchmark results, and enterprise feedback (e.g., HubSpot 92.8% score on CRM tasks, 30% latency reduction) comes from early testing and is not independently verified. The post gives no absolute pricing for Haiku 5.5, only relative reductions; its updated tokenizer uses slightly more tokens per task, which cost calculations account for.

[Source](https://www.anthropic.com/claude-haiku-5-5)
