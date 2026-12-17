---
article_id: 76fc92e539f26f5b10df
source_content_hash: ffee78614b542296900cd741b2b8cab4b7a83108d6ffcb9fd761b8401719186f
source_summary_hash: f6b55413fbdd6a67acb293e302d7ef539b399646cc189b3e31e6febe89184d3a
generated_at: '2026-12-16T12:53:58+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The experimental results reveal that Seed Diffusion Preview can achieve
  a code inference speed of 2,146 tokens/s
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:53:58+00:00'
  input_hash: a0a50f7fa84bfe195b609544febbee1559fadbf068912529df533b52f41e5e9b
---

# Seed Diffusion Preview: A Discrete Diffusion Language Model for Code

The blog introduces ByteDance Seed's experimental Seed Diffusion Preview, which tests discrete diffusion on structured code generation using two-stage mask/edit training, constrained-order learning, on-policy parallel decoding, block-wise sampling, and KV caching. Official experiments report 2,146 tokens/s, 5.4 times the speed of similar-scale autoregressive models, with comparable quality on multiple code benchmarks; its CanItEdit pass@1 score was 54.3 versus 50.5 for autoregressive models.

## Practical use

It provides a reference for coordinating training, parallel decoding, and system optimization in diffusion language models, and for evaluating global correction in code editing.

## Evidence and limitations

These are official results for a preview model in the code domain, without validation of general natural-language capability or broader deployment. Speed depends on training, block-wise inference, and an internal optimized system, so it cannot be directly extrapolated to other hardware or workloads.

[Source](https://seed.bytedance.com/en/blog/seed-research-seed-diffusion-preview-released-a-diffusion-language-model-delivering-breakthrough-2-146-tokens-s-inference-speed)
