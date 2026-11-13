---
article_id: 7ad561be51ffa64b50b1
source_content_hash: d85f9547d4c5cc7ef5800ca4a7dc18c2837fe2a3840ff2807b26f87e4d9c4583
source_summary_hash: 0f0b95a31278684a61df79f3aec4f6476ed75142615f724216a374b8a5c7cc4e
generated_at: '2026-11-13T10:51:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: First, helpful and harmful weights are scattered across the entire
  range of virtual weight magnitudes.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:13+00:00'
  input_hash: 0e938a6cd3c9b49333797d687fa0b17e1cde3d67762d70520096f113e18bbfd9
---

# Characterizing Interference Weights in a Tiny Language Model

The study decomposes a one-layer transformer into virtual weights between tokens, positions, features, and outputs, using Fisher effectiveness to measure output impact and post-ablation loss change to classify weights as helpful or harmful. Experiments find that large weights do not necessarily carry useful computation, while the most effective weights are mainly helpful; deleting the least effective 70% of virtual weights increased test loss by only about 0.01 nats. Still, the unfolded model retains many helpful connections, and the authors suggest obtaining a sparse, interpretable global computational structure may require a better representation basis.

## Practical use

Offers concrete methodology for circuit analysis: combining output impact with ablation loss to select connections, avoiding inferring function from weight magnitude alone, and checking fidelity via post-pruning test loss.

## Evidence and limitations

Evidence comes from a single small, normalization-free one-layer model; some metrics involve approximations, and transcoder reconstruction error is kept separate and unscored. Effectiveness cannot fully separate helpful from harmful connections, and the methods are hard to scale directly to frontier models; pruning virtual weights is not equivalent to compressing the original model's parameters.

[Source](https://transformer-circuits.pub/2026/interference_effectiveness_helpfulness/index.html)
