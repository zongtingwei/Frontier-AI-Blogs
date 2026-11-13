---
article_id: 303c7f3dc85f3c3be420
source_content_hash: fddca16dea84555f093e6d367bfcd465f3633fa5b271ed9b0b142cd0f6a59c4e
source_summary_hash: b8d480de2d10ffad264ae6be6524bb0f475d7235ab47d1476c22ef8065a72245
generated_at: '2026-11-13T10:52:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The main change in the J++ lens is to cluster the activations at each
  layer
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:13+00:00'
  input_hash: 2e8386811bc6005ba9f72639a30eccbbdae4890f2a66c829f560ded30fe89231
---

# Circuits Updates – October 2026

This research brief introduces the J++ lens: to address noise contaminating the average Jacobian matrix in J-lens, it first clusters activations at each layer, fits Jacobians per cluster, then combines them with learned weights. The method also incorporates R-lens's per-layer relevance propagation and pseudo-readout token filtering while keeping a single linear map per layer; the team reports it more reliably reveals intermediate latents involved in reasoning on the tasks tested, and has released code, lenses, and an interactive demo.

## Practical use

Useful for researchers studying model intermediate representations to learn how to filter noisy gradients, and as an implementation reference for J-lens replacement components.

## Evidence and limitations

The authors explicitly frame this as preliminary research communication; the page gives no evaluation scale, specific scores, or model coverage, so readout results cannot be taken as a complete explanation of model reasoning.

[Source](https://transformer-circuits.pub/2026/october-update/index.html)
