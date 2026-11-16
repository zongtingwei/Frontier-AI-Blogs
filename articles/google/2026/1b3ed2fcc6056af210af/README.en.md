# Gemma 4 QAT Models Reduce Memory Requirements on Mobile and Laptops

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-05

The blog releases Quantization-Aware Training checkpoints for Gemma 4, simulating quantization during training to limit quality loss after compression. The release covers Q4_0 and a mobile-specialized format using static activations, channel-wise quantization, targeted 2-bit compression of token-generating components, and embedding and KV-cache optimization. Google reports reducing E2B memory to 1GB, with the text-only version without Per-Layer Embeddings requiring less than 1GB, and higher overall quality than standard PTQ baselines.

## Practical use

Developers can choose GGUF with llama.cpp, vLLM, Ollama, LM Studio, LiteRT-LM, Transformers.js, MLX, and other workflows for desktop, mobile, web, or server deployment, while MTP QAT checkpoints preserve MTP acceleration.

## Evidence and limitations

Quality comparisons and memory figures are official reports, with no detailed benchmark scores in the article. The VRAM table gives approximate loading requirements; actual speed, battery use, and quality depend on device and configuration.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4)
