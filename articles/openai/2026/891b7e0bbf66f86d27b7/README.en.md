# Build more responsive apps with the Decisions API

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-22

OpenAI announced the Decisions API, built on GPT-6 Luna via the Responses API, delivering up to 10x faster near-real-time decision speeds than GPT-6 Luna for bounded-answer tasks like classification, routing, and next-action judgment. Developers define questions and allowed answers and supply text, image, or native JSON context; the API returns three answer types: predicate (a 0-to-1 probability), choice (predefined options with probabilities and confidence), and score (weighted average by scoring tiers). New additions over the beta include native GPT-Live integration, cached-input pricing, US and EU inference residency, up to 400 questions per request (double the previous cap), and expanded availability across several Asian regions. Pricing is $0.10 per million input tokens ($0.01 per million cached input tokens), billed only on input tokens with no output token charges.

## Practical use

Helps developers build low-latency, low-cost real-time decision features such as transaction categorization, customer support agent routing and escalation, and expression or clarification decisions in GPT-Live voice sessions. The post provides guidance on choosing among predicate/choice/score, a Decisions Playground entry point, developer docs, and pricing to estimate costs directly.

## Evidence and limitations

The 10x speedup is OpenAI self-reported, measured against GPT-6 Luna via the Responses API. Pricing and regional availability (US, EU, parts of Asia) follow the official pricing guide at publication time; the GPT-Live demo was time-limited, and specific rates and caching details should be confirmed in the developer documentation.

[Source](https://openai.com/index/decisions-api)
