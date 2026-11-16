---
article_id: e1e05d9c4ae8adebffb2
source_content_hash: 3967815090fb5c0cac04a8a3a7114ada79cf09231713a6b7d70c94f60571d9ec
source_summary_hash: 55dfbfeca823a7de15b560f05a5a32f923a2afeca0cf1478f40eaeaed0c87eed
generated_at: '2026-11-16T11:06:37+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 60-layer Perceiver AR with context length 8192 outperforms a 42-layer
  Transformer-XL
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:37+00:00'
  input_hash: 0769ab82755ae49e0616e0b0edc90fa046cd6367eeec22dec8003ff4d45b0e05
---

# Perceiver AR: A General-Purpose, Long-Context Autoregressive Generation Architecture

The blog introduces Perceiver AR, an autoregressive architecture supporting long contexts. It maps the input sequence to a latent space aligned one-by-one with target tokens via cross-attention, with masking to preserve autoregression, decoupling input length from model depth and attending to inputs up to roughly 50x longer than standard Transformers. On ImageNet 64x64, PG-19, and MAESTRO benchmarks, it reportedly achieved then state-of-the-art results; a 60-layer Perceiver AR with context 8192 outperformed a 42-layer Transformer-XL on a book-length generation task while running faster in wall-clock terms.

## Practical use

Useful for understanding how to extend autoregressive context length under limited compute; the decoupled design allows adapting compute budget at eval time and is insensitive to generation order, suiting multi-dimensional data like images and music.

## Evidence and limitations

Results are the blog's self-reported evaluations on TPUv3 hardware at the time, covering only image, language (PG-19), and music (MAESTRO) benchmarks; long-context benefits hold at around 1B parameters and do not necessarily extend to larger scales.

[Source](https://deepmind.google/blog/perceiver-ar-general-purpose-long-context-autoregressive-generation)
