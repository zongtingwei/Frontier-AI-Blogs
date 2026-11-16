---
article_id: 76fc92e539f26f5b10df
source_content_hash: 5bffc5bdccd4faaf456b613a010f9c3a52d164dcced2f9d298dbda8391ae8be2
source_summary_hash: 206e27c61d1300609a1d64a9ed0e4ae13f2fc9467214cb03d1c972ebdca7f716
generated_at: '2026-11-16T08:45:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: achieve a code inference speed of 2,146 tokens/s
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:52+00:00'
  input_hash: 9a2de889024ff828c12ceac054102f9adfbb93d8d7c308b1b180f566d4973d0e
---

# Seed Diffusion Preview: A Diffusion Language Model with 2,146 tokens/s Inference Speed

ByteDance Seed released the experimental diffusion language model Seed Diffusion Preview on July 31, 2025, using structured code generation as the test domain for the discrete diffusion approach. The technical approach includes two-stage diffusion training (masked infilling plus edit-distance-based editing training), constrained order training, and on-policy learning-based parallel decoding, with engineering optimizations such as block-level parallel sampling and KV cache. The team reports a code inference speed of 2,146 tokens/s, 5.4x faster than similarly sized autoregressive models, comparable code generation benchmark performance, and a pass@1 of 54.3 vs 50.5 over autoregressive models on code editing tasks requiring global planning such as CanItEdit.

## Practical use

Shows concrete training strategies and engineering paths for inference acceleration with discrete diffusion language models; the paper and model page provide technical details useful for research on non-autoregressive decoding, code editing models, and block-level inference optimization.

## Evidence and limitations

It is an experimental Preview version validated only on structured code generation tasks; the reported speed and quality figures are based on the team's chosen benchmarks and do not cover natural language tasks or large-scale deployment. The team says it will continue exploring the model's scaling laws.

[Source](https://seed.bytedance.com/en/blog/seed-research-seed-diffusion-preview-released-a-diffusion-language-model-delivering-breakthrough-2-146-tokens-s-inference-speed)
