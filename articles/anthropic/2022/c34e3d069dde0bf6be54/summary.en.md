---
article_id: c34e3d069dde0bf6be54
source_content_hash: 560bb9e1071cc41089e91c7c0eb451da59c441d29f8571fe106a2bb7346d8b3d
source_summary_hash: f1c12593aaabac8d882c481f56a51c684e960e53cc1500b27a3043cd745eff14
generated_at: '2026-12-13T13:06:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: models can be made more monosemantic without increas- ing the loss
  by just changing which local minimum the training process finds
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:07:07+00:00'
  input_hash: b88c83cea75746c8213c171a864bf1b740b0917c37bc6fdc6c973e2f53559e8b
---

# Engineering Monosemanticity in Toy Models

A technical report by Adam S. Jermyn, Nicholas Schiefer, and Evan Hubinger explores actively engineering monosemanticity in toy models using a two-layer architecture (linear layer with bias, nonlinearity, linear output) whose nonlinearity dimension k can be set independently of input dimension d and feature count N, tested on three tasks (feature decoder, random reprojector, absolute value calculator) with N=512, d=64, sparse and unevenly frequent features (uniform and power-law). Key findings: sparse features allow training to find local minima with nearly identical loss but very different monosemanticity; more monosemantic minima have moderately negative neuron biases while polysemantic ones have positive biases, so negative initial bias plus slow weight decay applied only to biases robustly guides training into highly monosemantic minima, matching L1 regularization in effectiveness; more neurons per layer increases monosemanticity at higher compute cost, while naive sparsification significantly hurts performance; findings hold for ReLU and GeLU activations and both frequency distributions, with unclear results for SoLU. Mechanistic analysis finds single monosemantic neurons denoise interference and output feature magnitude estimates, pairs of them distinguish real features from interference, and remaining polysemantic neurons implement an approximately identity-like low-rank linear map for adjusting output confidence.

## Practical use

Gives interpretability researchers a concrete training recipe (negative initial bias plus bias-only slow weight decay) with its applicability conditions, quantitative monosemanticity metrics, and a mechanistic account of the division of labor between monosemantic and polysemantic neurons, useful for designing follow-up sparse autoencoder or feature engineering experiments.

## Evidence and limitations

All conclusions rest on synthetic toy models (N=512, d=64) and three specific tasks, untested on real language models or real data; the negative-bias method is sensitive to the weight decay rate (the absolute value task needs higher learning rate or lower decay rate), SoLU experiments were inconclusive, and the algorithm of the most polysemantic model remains unexplained—mechanistic interpretation covers only monosemantic-limit models on the feature decoder task.

[Source](https://arxiv.org/pdf/2211.09169)
