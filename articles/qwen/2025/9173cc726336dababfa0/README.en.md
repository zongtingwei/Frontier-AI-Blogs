# Qwen3Guard: Real-Time Safety for Your Token Stream

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-23

Qwen3Guard is a safety guardrail model built on Qwen3 and fine-tuned for safety classification. It classifies user prompts and model responses with risk levels and categories. Qwen3Guard-Gen targets offline annotation, dataset filtering, and safety rewards, while Qwen3Guard-Stream performs low-latency token-by-token detection during generation; both variants come in 0.6B, 4B, and 8B sizes and support 119 languages and dialects. The model uses Safe, Unsafe, and Controversial labels, and the blog demonstrates safety reinforcement learning and real-time intervention without retraining.

## Practical use

It can support prompt and response moderation, dataset safety annotation, reinforcement-learning safety rewards, and real-time risk interception during generation; the three-tier labels allow application-specific strictness.

## Evidence and limitations

The performance claims are based on the major safety benchmarks and examples described in the blog and are official reported results. The original does not provide complete scores, false-positive or false-negative rates, latency, hardware cost, or per-language validation; safety classification does not replace human or system-level review.

[Source](https://qwenlm.github.io/blog/qwen3guard)
