---
article_id: 6a9179dfe54eddbc268d
source_content_hash: dc526ada6a71d99c1b2d69505138cd55c54e15048fc4099d266310ed1c2da627
source_summary_hash: bef586e48ecbb18618d120be28b5ce9d5c773fbcff7ff99be021f795c9045acc
generated_at: '2026-12-19T06:35:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: o1‑mini excels at STEM, especially math and coding—nearly matching
  the performance of
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:22+00:00'
  input_hash: 195d23a44bf52ac50d23edb7602f60df4403d3886a9b204c01a962ef2ceef95f
---

# OpenAI o1-mini: A Cost-Efficient Model for STEM Reasoning

The blog introduces o1-mini, a smaller model optimized for STEM reasoning during pretraining and trained with the same high-compute reinforcement learning pipeline as o1. At release (September 2024), it scored 70.0% on AIME math competition problems (vs. 74.4% for o1 and 44.6% for o1-preview), reached 1650 Elo on Codeforces, and beat GPT-4o on some benchmarks like GPQA and MATH-500, but was weaker on non-STEM factual knowledge tasks like MMLU. It was initially available to tier 5 API users at 80% lower cost than o1-preview, and as an alternative for ChatGPT Plus, Team, Enterprise, and Edu users with higher rate limits and lower latency—roughly 3-5x faster than o1-preview in examples.

## Practical use

Useful for understanding o1-mini's positioning and performance data at the time: suited to applications needing reasoning without broad world knowledge. Its safety evaluations (e.g., StrongREJECT jailbreak score of 0.83 vs. GPT-4o's 0.22) serve as a reference for comparing model safety.

## Evidence and limitations

Data reflects the September 2024 release; o1-mini has since been retired from the API. Results are officially self-reported benchmarks and human preference evaluations, not third-party reviewed; non-STEM factual knowledge (dates, biographies, common-sense QA) was only comparable to smaller models like GPT-4o mini.

[Source](https://openai.com/index/openai-o1-mini-advancing-cost-efficient-reasoning)
