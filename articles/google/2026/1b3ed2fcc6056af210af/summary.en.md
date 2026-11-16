---
article_id: 1b3ed2fcc6056af210af
source_content_hash: bd50a5d2f94ca4db6d01eec5ba381e824b78e87cb8c290e1bdb5a598e544ed70
source_summary_hash: 7d1ad9dae8b445ca09326a600eda068a841df23e3e9026d6e2d759f8dd3d3f7d
generated_at: '2026-11-16T11:21:09+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Today, we are releasing new checkpoints optimized with Quantization-Aware
  Training
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:09+00:00'
  input_hash: 361ad437954d788676f318c44566b2272bd33baa8b7f85542f25c313ad7a7ade
---

# Gemma 4 QAT Models Reduce Memory Requirements on Mobile and Laptops

The blog releases Quantization-Aware Training checkpoints for Gemma 4, simulating quantization during training to limit quality loss after compression. The release covers Q4_0 and a mobile-specialized format using static activations, channel-wise quantization, targeted 2-bit compression of token-generating components, and embedding and KV-cache optimization. Google reports reducing E2B memory to 1GB, with the text-only version without Per-Layer Embeddings requiring less than 1GB, and higher overall quality than standard PTQ baselines.

## Practical use

Developers can choose GGUF with llama.cpp, vLLM, Ollama, LM Studio, LiteRT-LM, Transformers.js, MLX, and other workflows for desktop, mobile, web, or server deployment, while MTP QAT checkpoints preserve MTP acceleration.

## Evidence and limitations

Quality comparisons and memory figures are official reports, with no detailed benchmark scores in the article. The VRAM table gives approximate loading requirements; actual speed, battery use, and quality depend on device and configuration.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4)
