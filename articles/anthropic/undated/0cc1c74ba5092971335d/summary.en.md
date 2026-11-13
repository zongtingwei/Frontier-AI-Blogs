---
article_id: 0cc1c74ba5092971335d
source_content_hash: ec4d9aec7a52a5acede1d125b7ffbededb1353d30f3694abda65bb478093abc5
source_summary_hash: 9f2855c6aeebee140e292cd253245cc9c3a9a09687c1c97e49ab57e3c7782e44
generated_at: '2026-11-13T10:52:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we cannot claim to have conclusively put the blame on Adam
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:14+00:00'
  input_hash: 9b4a8ffd6eccc963ad7244a68896b5342651cc80c16a3cf3cdf57eb7f1c79f5e
---

# Privileged Bases in the Transformer Residual Stream

The article investigates why the Transformer residual stream shows unusually large activations on specific coordinates, using per-token cross-coordinate kurtosis and random rotation tests to probe basis preference. In a roughly 200M-parameter model, experiments modifying normalization and separating computation from residual-stream bases show the model trains and runs fine without such preference, with heavy-tailed behavior closer to the computation basis. The authors therefore reject LayerNorm and floating-point precision as primary explanations, tentatively naming Adam's per-dimension normalization as the strongest candidate mechanism.

## Practical use

Provides kurtosis and rotation experiment approaches for studying coordinate dependence in representations, and helps distinguish structures needed by model function from coordinate preferences produced by training.

## Evidence and limitations

Experiments focus on a specific model and training setup; causality is not yet confirmed by swapping optimizers or rotating Adam states alone. Kurtosis near 3 also cannot sufficiently prove the absence of a privileged basis.

[Source](https://transformer-circuits.pub/2023/privileged-basis/index.html)
