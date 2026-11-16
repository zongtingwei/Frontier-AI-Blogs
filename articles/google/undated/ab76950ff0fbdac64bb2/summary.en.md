---
article_id: ab76950ff0fbdac64bb2
source_content_hash: 0941a6194d3c36ea065ae606190431d5a363eacaefffce13db1128997b672dcd
source_summary_hash: bcdc6f4101e06cf4f1b5230783ae69a485b49fa986068f742c353763859fc631
generated_at: '2026-11-16T15:51:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: is cost-efficient and fast, optimized for high-volume, latency-sensitive
  tasks like translation and classification
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: 750cda06c63b7b53e731bc8bad3ef476b30a77f9d30e7a4d59587dd7f91d8951
---

# Gemini 2.5 Flash-Lite Model Card

This is the official model card for Gemini 2.5 Flash-Lite (released September 26, 2025), a hybrid-reasoning model with switchable thinking, sparse MoE architecture, and native multimodal support (text, image, audio, video input), with a 1M-token context window and 64K-token output. It targets high-throughput, low-latency, cost-sensitive tasks such as translation and classification, was trained on TPUs with JAX and ML Pathways using deduplicated, safety- and quality-filtered web, code, image, audio, and video data, and outperforms 2.0 Flash-Lite broadly (e.g., SWE-Bench Verified 31.6% single-attempt / 27.6% thinking mode, GPQA diamond 64.6%–71.7%, LiveCodeBench v5 up to 58.4%). The Preview (09-2025) version released September 25, 2025 improves instruction following, conciseness, multimodality, and translation; safety testing included manual and automated red teaming, with a preachy tone as the main safety limitation.

## Practical use

Helps developers quickly understand the model's capability boundaries, benchmark scores, and suitable use cases for selection in high-concurrency, low-latency applications; safety evaluation results and known limitations inform risk assessment and deployment decisions.

## Evidence and limitations

Benchmark scores depend on specific settings (e.g., pass@1, AI Studio API default sampling); Aider results are not directly comparable to the official leaderboard due to setup differences, some benchmarks come from third-party leaderboards, and evaluation procedures were updated so results are not directly comparable to older model cards. Frontier Safety assessments borrowed Gemini 2.5 Pro Preview results rather than directly evaluating Flash-Lite, some safety evaluations were automated rather than human or red-team based, and the knowledge cutoff is January 2025.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Flash-Lite-Model-Card.pdf)
