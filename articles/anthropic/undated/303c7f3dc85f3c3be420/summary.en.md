---
article_id: 303c7f3dc85f3c3be420
source_content_hash: 571920f79299831b6bcfe2d4c32ed66ac703bb87b6277735462aa3151a3cce1a
source_summary_hash: 9c372ef2f7e303734bf547d370aff9d2315a87a3ea767287821e04ae46f9a5c6
generated_at: '2026-12-13T12:43:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: cluster the activations at each layer and fit a separate Jacobian to
  each cluster
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:14+00:00'
  input_hash: 1c3efc85312154f76e18ded59c80bd3266a27cebbaa71ca93e8151e7d3f28e1e
---

# Circuits Updates – October 2026

Anthropic's interpretability team's monthly update introduces J++ lens, an improvement over J-lens. The method clusters activations layer by layer, fits a separate Jacobian to each cluster, and combines them with learned weights to discard clusters producing noisy readouts; it also incorporates R-lens's layer-wise relevance propagation backpropagation and post-hoc filtering of pseudo-readout tokens. The output remains a single linear map per layer that can directly replace J-lens. The blog states that in its evaluations, J++ lens more reliably presents the intermediate latent variables a model uses in its reasoning than J-lens or R-lens, and code, lenses, and an interactive Neuronpedia demo have been released.

## Practical use

Interpretability researchers can use the cluster-Jacobian and learned-weight-combination improvements as a reference, and directly try the released code, model lenses, and online demo to reproduce or compare experiments as a J-lens replacement.

## Evidence and limitations

The update explicitly states the work is preliminary experimentation, not a mature paper; the improvement claims rest only on the team's own reported evaluations with no independent verification, and the released code and demo reflect only their state at publication.

[Source](https://transformer-circuits.pub/2026/october-update/index.html)
