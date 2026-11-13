---
article_id: 745cade4a69feb19eaa9
source_content_hash: 9f56fecf14670e41b9606d10332295347dbc23de922903ff69a5ea18b1bcefd5
source_summary_hash: 29e68dee48e53d85a45472bee1100775022471b063383272096557979b84f52b
generated_at: '2026-11-13T10:53:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our main contribution, invertible 1x1 convolutions, leads to significant
  modeling improvements.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:54:55+00:00'
  input_hash: 42606d4d22932e281a479b669d929d76e166f9adf8887f5db4de171b56c283ea
---

# Glow: Better reversible generative models

The article introduces the flow-based generative model Glow, which replaces fixed channel permutations with invertible 1x1 convolutions and supports larger-scale training through a simplified architecture and activation normalization. The model enables exact latent inference and log-likelihood computation, demonstrating high-resolution face generation, interpolation, and manipulation of inputs using few attribute labels. The authors report generating a 256x256 image takes about 130 ms on an NVIDIA 1080 Ti, with code and an online demo released.

## Practical use

Well suited for learning invertible convolutions, coupling layers, and latent-space editing, and for weighing trade-offs between exact inference, efficient sampling, and model scale.

## Evidence and limitations

Improvements over RealNVP do not cover all benchmarks in the table, with CIFAR-10 as an exception. The article also acknowledges likelihood performance still trails some other models, and the face model, roughly 200M parameters and 600 convolution layers, is costly to train.

[Source](https://openai.com/index/glow)
