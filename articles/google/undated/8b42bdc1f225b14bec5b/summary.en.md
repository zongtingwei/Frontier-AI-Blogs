---
article_id: 8b42bdc1f225b14bec5b
source_content_hash: b62578e42e1ac3eab6a6bb9bb252e42eba7ad2b4e207a939811a53c677dbadb1
source_summary_hash: d3820581432e6f89aeef0d4cba548127d908b3f82ca097880ddcfedf2c7d46fc
generated_at: '2026-11-24T06:27:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Based on the 26B A4B Mixture-of-Experts (MoE) Gemma 4 architecture
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:28:04+00:00'
  input_hash: 0b0877593f0ed77e91b8351198053c7c2d3e88f587ddaf1616681e8318de1c0c
---

# DiffusionGemma Model Card

DiffusionGemma is a Google DeepMind open generative model built on the 26B A4B MoE Gemma 4 architecture, with 25.2B total parameters and 3.8B active. It uses an encoder-decoder design: the encoder pre-fills and caches prompt context, while the decoder denoises a 256-token canvas in parallel with bidirectional attention, enabling block-wise autoregressive sampling. It supports text, image, and video inputs (January 2025 data cutoff, pretrained on 140+ languages, 35+ usable out of the box), a 256K context window, and 128 experts with 8 active plus 1 shared expert per token. Benchmarks mostly trail the same-size Gemma 4 26B A4B (e.g., MMLU Pro 77.6% vs 82.6%, AIME 2026 69.1% vs 88.3%), though HLE no tools is slightly higher (11.0% vs 8.7%). The report states 15-20 tokens per forward pass with the recommended Entropy Bound sampler on H100 FP8 at low batch, with user-level speed exceeding 1100 tokens/second, and gives best practices such as up to 48 denoising steps, entropy bound 0.1, adaptive stopping, thinking-mode control tokens, multimodal input ordering, and image token budgets of 70-1120.

## Practical use

Helps developers understand how diffusion language models differ architecturally (block-wise denoising vs token-by-token autoregression), with concrete inference configurations and performance trade-offs for assessing low-batch, high-throughput local or single-accelerator deployment, plus guidance on sampling parameters, thinking modes, and multimodal input ordering.

## Evidence and limitations

All figures are official self-reported model card data; benchmark comparisons target instruction-tuned versions and depend on specific sampling configurations, with most benchmarks below Gemma 4 of the same size, and speed figures rely on specific H100 FP8 low-batch conditions. The report notes biased training data and a January 2025 knowledge cutoff, possible factual errors, and that safety evaluations are self-reported.

[Source](https://ai.google.dev/gemma/docs/diffusiongemma/model_card)
