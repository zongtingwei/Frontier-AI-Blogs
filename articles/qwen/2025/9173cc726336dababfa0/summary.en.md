---
article_id: 9173cc726336dababfa0
source_content_hash: 48656c19aa8dfac50f451f76272ff031aa595a0c4bba07da0bc8649306c33c1e
source_summary_hash: 6fa0735bc20c4383545d7a117c7b9157d66f3eef3b8f1004447de393a4ef5238
generated_at: '2026-11-16T13:02:18+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Qwen3Guard achieves state-of-the-art performance on major safety benchmarks
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:02:18+00:00'
  input_hash: 55ab94e9f4f19c84df699a87fbaec66ee4d0a98a9da93ebd5a2cf178fb5fe83a
---

# Qwen3Guard: Real-Time Safety for Your Token Stream

Qwen3Guard is a safety guardrail model built on Qwen3 and fine-tuned for safety classification. It classifies user prompts and model responses with risk levels and categories. Qwen3Guard-Gen targets offline annotation, dataset filtering, and safety rewards, while Qwen3Guard-Stream performs low-latency token-by-token detection during generation; both variants come in 0.6B, 4B, and 8B sizes and support 119 languages and dialects. The model uses Safe, Unsafe, and Controversial labels, and the blog demonstrates safety reinforcement learning and real-time intervention without retraining.

## Practical use

It can support prompt and response moderation, dataset safety annotation, reinforcement-learning safety rewards, and real-time risk interception during generation; the three-tier labels allow application-specific strictness.

## Evidence and limitations

The performance claims are based on the major safety benchmarks and examples described in the blog and are official reported results. The original does not provide complete scores, false-positive or false-negative rates, latency, hardware cost, or per-language validation; safety classification does not replace human or system-level review.

[Source](https://qwenlm.github.io/blog/qwen3guard)
