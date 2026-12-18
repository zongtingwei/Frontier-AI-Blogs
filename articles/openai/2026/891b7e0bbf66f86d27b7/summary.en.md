---
article_id: 891b7e0bbf66f86d27b7
source_content_hash: 42e091319a3432df6d47f5c17eb28ccccf0489b63410036d21330f7fc8049fad
source_summary_hash: 325728cc250ac3dc7a7eaba3626e28a128537b7b21161f2dfe8600c3a586275c
generated_at: '2026-12-18T01:58:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: helping applications and agents make near real-time decisions from
  text, images, and structured inputs up to 10x faster
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:35+00:00'
  input_hash: 5aa74c81782b5ee871d046622e60f64376e2a6a918dc2760c1fffe9b243074d6
---

# Build more responsive apps with the Decisions API

OpenAI announced the Decisions API, built on GPT-6 Luna via the Responses API, delivering up to 10x faster near-real-time decision speeds than GPT-6 Luna for bounded-answer tasks like classification, routing, and next-action judgment. Developers define questions and allowed answers and supply text, image, or native JSON context; the API returns three answer types: predicate (a 0-to-1 probability), choice (predefined options with probabilities and confidence), and score (weighted average by scoring tiers). New additions over the beta include native GPT-Live integration, cached-input pricing, US and EU inference residency, up to 400 questions per request (double the previous cap), and expanded availability across several Asian regions. Pricing is $0.10 per million input tokens ($0.01 per million cached input tokens), billed only on input tokens with no output token charges.

## Practical use

Helps developers build low-latency, low-cost real-time decision features such as transaction categorization, customer support agent routing and escalation, and expression or clarification decisions in GPT-Live voice sessions. The post provides guidance on choosing among predicate/choice/score, a Decisions Playground entry point, developer docs, and pricing to estimate costs directly.

## Evidence and limitations

The 10x speedup is OpenAI self-reported, measured against GPT-6 Luna via the Responses API. Pricing and regional availability (US, EU, parts of Asia) follow the official pricing guide at publication time; the GPT-Live demo was time-limited, and specific rates and caching details should be confirmed in the developer documentation.

[Source](https://openai.com/index/decisions-api)
