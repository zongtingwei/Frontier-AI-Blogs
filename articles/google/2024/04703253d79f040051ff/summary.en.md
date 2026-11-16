---
article_id: 04703253d79f040051ff
source_content_hash: dffb824c24584981e3187fd203cbdc1f65d63404590fdb20df424979ef8dcac8
source_summary_hash: 999e009775ccd70e7e46890038b4fdc41c2aaf67f5c734f0dfed32820eebdf3b
generated_at: '2026-11-16T11:06:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: an LLM must synthesize the complex information in the document and
  generate a long-form response
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:09+00:00'
  input_hash: 43aae38cf2f5dc98cd83a501fde46858fb8f6670ca285ffa870819e2d51d3094
---

# FACTS Grounding: A New Benchmark for Evaluating LLM Factuality

The blog introduces FACTS Grounding, a benchmark from Google DeepMind and Google Research with 1,719 examples requiring models to generate long-form responses grounded in a provided document; examples are split into a public set (860) and a private held-out set (859), with documents up to 32,000 tokens across finance, technology, retail, medicine and law, covering summarization, Q&A and rewriting tasks but excluding creativity, mathematics and complex reasoning. Evaluation uses three frontier LLM judges — Gemini 1.5 Pro, GPT-4o and Claude 3.5 Sonnet — scoring responses in an eligibility phase and a grounding-accuracy phase, with results published on a Kaggle leaderboard.

## Practical use

Learn how a long-document factuality benchmark is designed (two-phase judging, multiple judges to reduce same-family bias, public/private splits against contamination), and how to evaluate models on the public set or submit them to the leaderboard.

## Evidence and limitations

Judging is automated via LLMs (validated against human raters); the benchmark explicitly excludes tasks requiring reasoning, math or creativity and tests only basic factuality; the blog acknowledges benchmarks can be quickly overtaken and will be iterated.

[Source](https://deepmind.google/blog/facts-grounding-a-new-benchmark-for-evaluating-the-factuality-of-large-language-models)
