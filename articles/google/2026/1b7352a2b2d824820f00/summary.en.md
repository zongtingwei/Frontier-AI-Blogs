---
article_id: 1b7352a2b2d824820f00
source_content_hash: 0da5561e1d6886d08fe0db7c2ed08dcc01c834ba5563ae34596109c3b5c4f4b5
source_summary_hash: 8d36caa64114d99006671dd7363e2e2fb2a2049314cf27a92cd20ecfb8593cb1
generated_at: '2026-11-16T11:22:28+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The target model then verifies all of these suggested tokens in parallel.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:22:28+00:00'
  input_hash: 7d5987f6ca75a080e0223e6d4c567fc50dc21264f53fc1a8d6478801696a1895
---

# Gemma 4 Multi-Token Prediction Drafters Accelerate Inference Through Speculative Decoding

The blog introduced multi-token prediction drafters for Gemma 4: a lightweight model predicted several tokens before the target model verified them in parallel, while the drafter reused the target model’s activations and KV cache to reduce redundant computation. Google reported up to a 3x speedup on the tested hardware and inference frameworks with no loss of output quality; specifically, the 26B mixture-of-experts model achieved up to approximately 2.2x acceleration on Apple Silicon when processing requests in batches of 4 to 8. The drafters were released at the time under Apache 2.0 for both workstation and edge models.

## Practical use

This offers a technical reference for reducing generation latency in local coding assistants, voice interfaces, or multi-step agents, with particular attention to matching drafters, inference frameworks, and batch sizes.

## Evidence and limitations

The maximum speedups came from official testing and depended on hardware, model, and batch configuration; they do not represent end-to-end acceleration for every request. The article did not fully enumerate test conditions or provide quantified battery-life improvements.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/multi-token-prediction-gemma-4)
