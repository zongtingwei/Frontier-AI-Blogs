---
article_id: b8c7c31876db4bb3a5ac
source_content_hash: 5166762b95b7eeefc277f6564a0173e27a51ff7f1b9a72d7bc6c32ea54460d8e
source_summary_hash: 0b51a292acdaf97d5d314edeb90dd3990bf939d9809e5b7a6a13efb9c9ee1d9d
generated_at: '2026-11-19T05:51:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: General-purpose, long-context autoregressive modeling with Perceiver
  AR
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:52:19+00:00'
  input_hash: 8e73a28fceff352873ed5bd8e73e97ce09f717b376c4769d0a25c201974c5ca6
---

# General-purpose, long-context autoregressive modeling with Perceiver AR

Perceiver AR is a modality-agnostic autoregressive architecture that uses causal-masked cross-attention to compress long inputs (over 100k tokens) into a small set of latents, then applies causal-masked self-attention over the latent stack, decoupling input length from model depth. The report shows the model can accurately handle dependencies at 130k token distance on a synthetic copying task, and achieves state-of-the-art or competitive density estimation on ImageNet 64x64 (3.40 bits/dim), PG-19 (test ppl 28.9), an internal books dataset, Wikitext-103, MAESTRO symbolic music, and SoundStream audio. It also demonstrates that latent count can be varied at test time to trade compute for quality, with training faster than standard Transformers and Transformer-XL at long context.

## Practical use

Useful for researchers modeling long sequences (long text, images, music, audio): it details architecture design, causal masking, rotary position encodings, cross-attention dropout, inference-time activation caching, reproducible benchmark configurations, and the code was publicly released at google-research/perceiver-ar.

## Evidence and limitations

Results reflect the report's experimental settings and TPUv2/v3 environments; contexts beyond 2k tokens on PG-19 gave no gains (authors cite a similar finding by Sun et al. 2021), and increasing context to 4096/8192 on Wikitext-103 was harmful. The books dataset is internal and unpublished; image and audio results are density estimates and samples requiring independent quality assessment, and test-time latent flexibility depends on position-specific parameters not learned during training.

[Source](https://arxiv.org/pdf/2202.07765)
