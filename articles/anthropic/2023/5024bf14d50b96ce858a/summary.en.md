---
article_id: 5024bf14d50b96ce858a
source_content_hash: 65706d42fd48176c29b1c642431c90dd54f914f25ecd3df65e484b35608e059c
source_summary_hash: f73cf399f3d8bab0001ec685d57893d970789d3a217584939fb153ab67876a8a
generated_at: '2026-11-13T10:51:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Overfitting corresponds to storing data points, rather than features,
  in superposition.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:21+00:00'
  input_hash: 10ee11a581d18b57af2dd604b3a83ef0d42d4fa0a4ba15c6234ba0678fe6271c
---

# Superposition, Memorization, and Double Descent

The article presents preliminary research training simple toy models on limited data, linking neural network superposition to overfitting and memorization. The authors observe that as dataset size varies, models shift between an overfitting regime that stores data points in superposition and a generalized regime that stores features, with double descent occurring during the transition. Discussion of verbatim memorization in language models serves as motivation, not as a verified mechanism in large models.

## Practical use

Provides a reference for studying memorization and generalization from a representation-mechanics angle, especially for distinguishing whether a model stores specific samples or generalizable features.

## Evidence and limitations

The conclusions come from preliminary exploration on highly simplified toy models and cannot be directly generalized to real large language models. The input provides no experimental parameters or complete quantitative curves.

[Source](https://www.anthropic.com/research/superposition-memorization-and-double-descent)
