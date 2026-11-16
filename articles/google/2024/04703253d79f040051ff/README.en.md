# FACTS Grounding: A New Benchmark for Evaluating LLM Factuality

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-12-17

The blog introduces FACTS Grounding, a benchmark from Google DeepMind and Google Research with 1,719 examples requiring models to generate long-form responses grounded in a provided document; examples are split into a public set (860) and a private held-out set (859), with documents up to 32,000 tokens across finance, technology, retail, medicine and law, covering summarization, Q&A and rewriting tasks but excluding creativity, mathematics and complex reasoning. Evaluation uses three frontier LLM judges — Gemini 1.5 Pro, GPT-4o and Claude 3.5 Sonnet — scoring responses in an eligibility phase and a grounding-accuracy phase, with results published on a Kaggle leaderboard.

## Practical use

Learn how a long-document factuality benchmark is designed (two-phase judging, multiple judges to reduce same-family bias, public/private splits against contamination), and how to evaluate models on the public set or submit them to the leaderboard.

## Evidence and limitations

Judging is automated via LLMs (validated against human raters); the benchmark explicitly excludes tasks requiring reasoning, math or creativity and tests only basic factuality; the blog acknowledges benchmarks can be quickly overtaken and will be iterated.

[Source](https://deepmind.google/blog/facts-grounding-a-new-benchmark-for-evaluating-the-factuality-of-large-language-models)
