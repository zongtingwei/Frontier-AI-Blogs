---
article_id: 3e180a1d02945c554043
source_content_hash: fe600a6cfef02b0577c01bb0801c00e4790bf8e6a09c41ffed161cada7e2faab
source_summary_hash: 00bd3e9a89b587b2f571c2d9f9dde0167207f41e9c2bc6bdba78ea8061607a99
generated_at: '2026-11-13T10:52:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: It’s clear that TopK represents a Pareto improvement over the standard
  SAE on the L0/MSE tradeoff
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:14+00:00'
  input_hash: 71aea8e7f0cf8c6709f088a984e74381c64e051b318ac67030062c9fdbeddb22
---

# Circuits Updates - June 2024

The article reports replication experiments on Gated SAE and TopK SAE: both improve the tradeoff between active feature count and reconstruction error over standard sparse autoencoders, while limited human blind evaluation found no clear interpretability differences, though high-K settings produced more hard-to-explain dense features. It also reviews attribution interventions, task-level dictionary evaluation, and multi-dimensional features, stressing that reconstruction metrics cannot substitute for tests of understanding model mechanisms.

## Practical use

Serves as a reference for choosing SAE training methods, inspecting dense features, and designing evaluations, especially the reminder to combine human interpretation, automated scoring, and task interventions rather than only optimizing reconstruction error.

## Evidence and limitations

It is a preliminary research update; human blind evaluation covered only 100 features, and automated scoring may be affected by low-activation distributions. Low error does not prove a better feature basis, and some conclusions depend on sparsity settings.

[Source](https://transformer-circuits.pub/2024/june-update/index.html)
