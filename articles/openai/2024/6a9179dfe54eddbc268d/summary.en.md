---
article_id: 6a9179dfe54eddbc268d
source_content_hash: 06feefd0112d0f827fe3345f50bb5dae9b87e646cb4e85eae781dc718da0e11b
source_summary_hash: d8ac9a8180da79a69ddf1c9eb76b66c0ffc33029e0242d339c91b0e2ea4ef141
generated_at: '2026-11-13T10:50:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: o1‑mini is a smaller model optimized for STEM reasoning during pretraining.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:07+00:00'
  input_hash: d05f7a0eb68d743452bae3dc029ac16dd265157b7d79108e562d4cfae20b247c
---

# OpenAI o1-mini

o1-mini is a smaller model optimized for STEM reasoning via targeted pretraining and the same high-compute reinforcement learning process as o1, achieving near-o1 results on math and coding benchmarks. Officially reported scores were 70.0% on AIME and 1650 Codeforces Elo, priced 80% below o1-preview at the time, but weaker on non-STEM factual knowledge and language tasks; the page later notes the model was retired from the API.

## Practical use

Illustrates the trade-offs between reasoning capability, knowledge breadth, latency, and cost for specialized small models, and how to choose models by task type.

## Evidence and limitations

Results come from official benchmarks and preference evaluations; the 3-5x speed advantage applies only to one word-reasoning example in the article and cannot be generalized, and historical pricing and access conditions do not reflect current status.

[Source](https://openai.com/index/openai-o1-mini-advancing-cost-efficient-reasoning)
