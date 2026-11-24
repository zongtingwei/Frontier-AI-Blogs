# DiffusionGemma Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived HTML](files/e44c10988d7064b366524e43d4f2bead60fdf3789c815552d53e4f04eb27f451.html?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 10 June 2026

DiffusionGemma is a Google DeepMind open generative model built on the 26B A4B MoE Gemma 4 architecture, with 25.2B total parameters and 3.8B active. It uses an encoder-decoder design: the encoder pre-fills and caches prompt context, while the decoder denoises a 256-token canvas in parallel with bidirectional attention, enabling block-wise autoregressive sampling. It supports text, image, and video inputs (January 2025 data cutoff, pretrained on 140+ languages, 35+ usable out of the box), a 256K context window, and 128 experts with 8 active plus 1 shared expert per token. Benchmarks mostly trail the same-size Gemma 4 26B A4B (e.g., MMLU Pro 77.6% vs 82.6%, AIME 2026 69.1% vs 88.3%), though HLE no tools is slightly higher (11.0% vs 8.7%). The report states 15-20 tokens per forward pass with the recommended Entropy Bound sampler on H100 FP8 at low batch, with user-level speed exceeding 1100 tokens/second, and gives best practices such as up to 48 denoising steps, entropy bound 0.1, adaptive stopping, thinking-mode control tokens, multimodal input ordering, and image token budgets of 70-1120.

## Practical use

Helps developers understand how diffusion language models differ architecturally (block-wise denoising vs token-by-token autoregression), with concrete inference configurations and performance trade-offs for assessing low-batch, high-throughput local or single-accelerator deployment, plus guidance on sampling parameters, thinking modes, and multimodal input ordering.

## Evidence and limitations

All figures are official self-reported model card data; benchmark comparisons target instruction-tuned versions and depend on specific sampling configurations, with most benchmarks below Gemma 4 of the same size, and speed figures rely on specific H100 FP8 low-batch conditions. The report notes biased training data and a January 2025 knowledge cutoff, possible factual errors, and that safety evaluations are self-reported.

[Source](https://ai.google.dev/gemma/docs/diffusiongemma/model_card)
