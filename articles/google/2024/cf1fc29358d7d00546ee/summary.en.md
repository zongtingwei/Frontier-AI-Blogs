---
article_id: cf1fc29358d7d00546ee
source_content_hash: 5d54c327446cf929c1f38fa5a71ea1cb091eeac40796ba67410d127163d8a81e
source_summary_hash: b0ad9e6ccedd185149878635c3829e71763321e0e216489a65729b8631bf6adc
generated_at: '2026-11-16T11:05:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: more than 400 sparse autoencoders with more than 30 million learned
  features in total
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:47+00:00'
  input_hash: 33e3fa651c3b3fbb9ab910784c426e66aabffdfb13ce8ce00cd87a0237c4ae44
---

# Gemma Scope: An Open Suite of Sparse Autoencoders for Gemma 2

The blog announces Gemma Scope, an open suite of sparse autoencoders (SAEs) trained at every layer and sublayer output of Gemma 2 2B and 9B, totaling over 400 SAEs with more than 30 million learned features for mechanistic interpretability research. It uses the new JumpReLU SAE architecture to reduce reconstruction error; training consumed roughly 15% of Gemma 2 9B's training compute and saved about 20 PiB of activations. The company also open-sourced Mishax, a tool enabling much of the interpretability work.

## Practical use

Interpretability researchers can use the freely available SAE weights and the Neuronpedia interactive demo to study how features evolve and compose across Gemma 2 layers, or extend work on circuit analysis, hallucinations, and jailbreaks.

## Evidence and limitations

Features are discovered automatically and their meanings require manual interpretation from activation examples, with substantial feature overlap likely; the blog provides no validated downstream application results.

[Source](https://deepmind.google/blog/gemma-scope-helping-the-safety-community-shed-light-on-the-inner-workings-of-language-models)
