---
article_id: fbe426d73ec2bff1687f
source_content_hash: 6b81b270e4a25b672de882674da1b214ac8275d2306abd062bc61da2f0fbd005
source_summary_hash: 3f8f885bd351f05a25e83e711e08bdb2b51c56757a7d3f76ef29e487588412fd
generated_at: '2026-11-13T10:56:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: applying perturbations to the word embeddings in a recurrent neural
  network rather than to the original input
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:13+00:00'
  input_hash: e0059ce4bfe59106e6c7c1f491850d77dad108533982dac77c6b096f070add3f
---

# Adversarial Training Methods for Semi-Supervised Text Classification

Because sparse high-dimensional inputs like one-hot word representations do not suit small direct perturbations, the paper extends adversarial training and virtual adversarial training to text by perturbing word embeddings in a recurrent neural network. The authors report state-of-the-art results at the time on multiple semi-supervised and purely supervised benchmarks, with visualizations and analysis showing improved word embedding quality and greater resistance to overfitting during training; code links are provided.

## Practical use

Offers a concrete path for transferring regularization methods designed for continuous inputs to discrete text, serving as a reference for using unlabeled data and controlling overfitting in text classification.

## Evidence and limitations

The summary lists no datasets, metrics, improvement magnitudes, or experimental configurations; the state-of-the-art claim is limited to the paper's benchmarks and does not directly generalize to all text tasks.

[Source](https://openai.com/index/adversarial-training-methods-for-semi-supervised-text-classification)
