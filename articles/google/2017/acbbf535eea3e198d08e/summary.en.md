---
article_id: acbbf535eea3e198d08e
source_content_hash: 502b864023b06984eb27673ba6cc51f9db8be93facddf8f8a2c96d8864937a32
source_summary_hash: 2ecdd5360cc4b44cbd51f099a364a79fa64999f39a38ae7a0ba80c367d652fd3
generated_at: '2026-11-16T15:50:55+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we interpret the output of a memory module with stochastic addressing
  as a conditional mixture
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:38+00:00'
  input_hash: 67a15361cfaee72b766d6ed0c1b773700e487422d2a007e77b2071a424f62fda
---

# Variational Memory Addressing in Generative Models

This DeepMind technical report interprets memory reads with stochastic addressing in generative models as a conditional mixture: a discrete address variable a selects an entry m_a from memory buffer M, which serves as context for a continuous latent variable z in a conditional VAE. The addressing process is trained via variational inference, optimizing a multi-sample variational lower bound with VIMCO so that target information guides memory lookup; similarity is computed as inner products of MLP embeddings, supporting O(|M||B||e|) batched computation, with training using K=4 posterior samples and minibatch size 32. Experiments show the model converges to NLL close to the optimal lookup table (log|M|) on MNIST train-on-recall and still works when memory is expanded to 2048 entries at test time; on Omniglot generative few-shot learning it reaches 68.8 nats, beating an unconditional VAE (90.8) and a soft-attention baseline (73.4), which degrades quickly with more distractor classes while this method stays near the theoretical optimum at 144 classes and |M| >= 2500; KL(q(a|x)||p(a)) can monitor memory usage. Applying the model directly also yields discriminative few-shot classification (e.g., 91% for 5-way 1-shot, 77% for 20-way 1-shot) without retraining.

## Practical use

Provides a concrete method for variational training of discrete addressing in memory-augmented generative models (VIMCO gradient estimation, embedding-based similarity, KL-decomposition monitoring), useful for designing generative few-shot learning or mixture-prior models with large memory slots, with quantitative soft-attention baselines and memory-scaling results.

## Evidence and limitations

Results rest on 2017 MNIST/Omniglot image experiments with deliberately simple architectures (no autoregressive connections or IAF); the train-on-recall task sometimes fails to converge for |M| > 512. Discriminative few-shot classification was not the report's main goal and those accuracies are indirect model estimates, and the report does not study other discrete gradient estimators such as NVIL or Gumbel-max.

[Source](https://arxiv.org/pdf/1709.07116)
