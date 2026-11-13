---
article_id: 6e4d7f671e0f7a009d20
source_content_hash: e6b7fa63b34dc2ced0f47b71d39eba9647f15f5a4bb4f06583470e48eb6b2c32
source_summary_hash: 6b80881ba82c3383bd33bbfbbd9d1e65c2d8c2d2da9e8c6cb1d61e1533772ecc
generated_at: '2026-11-13T10:56:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The non-vanilla variants perform pretty similarly on our evaluations
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:21+00:00'
  input_hash: 1ff66fc6ca61e5338b60154824580d34f7644f0f0c5e641c0ea788eeb674a182
---

# Circuits Updates - August 2024

This research update proposes two automated interpretability evaluations: having Claude judge, from activation examples, which feature among contrastive prompts is active, and which feature corresponds to the queried examples. Using these, the authors compare six sparse autoencoders and find that the non-vanilla variants overall outperform the standard L1 variant, though their differences are hard to reliably distinguish. A second set of preliminary experiments injects feature decoder vectors to get the model to explain features; this works better for simple concepts in early layers and is less reliable for complex concepts and larger models.

## Practical use

Offers SAE researchers a semantic evaluation approach beyond sparsity and reconstruction error, and shows feature-injection explanations can complement other methods.

## Evidence and limitations

The authors explicitly frame the results as preliminary; the evaluations cover only part of interpretability and rely on Claude's judgments. External methods were not rigorously reproduced under original settings, the JumpReLU reproduction discrepancy remains unresolved, and injected explanations are sensitive to scale.

[Source](https://transformer-circuits.pub/2024/august-update/index.html)
