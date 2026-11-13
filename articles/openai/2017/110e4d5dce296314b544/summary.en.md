---
article_id: 110e4d5dce296314b544
source_content_hash: c5f0ebb1ec7a375d1727fabf525c28e4659b1cafbab8fe9c6812802e8bb0a9ee
source_summary_hash: 95761747cd99cdcf360e0dd4f6d723fbfeb2926e8a296aaffe859c4df7498c90
generated_at: '2026-11-13T15:53:28+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We used AIS to estimate log-likelihoods for all models under consideration.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: c684f4ef7035fda2e2450abbb3d50c2ef0922ea7c0291c763198ab61493368f5
---

# Estimating Log-Likelihoods and Quantitatively Evaluating Decoder-Based Generative Models

The report proposes annealed importance sampling (AIS) for evaluating decoder-based generative models, estimating log-likelihoods through intermediate distributions connecting the prior and posterior with Hamiltonian Monte Carlo transitions and checking errors using bidirectional Monte Carlo (BDMC) on model-generated data; a fixed-variance spherical Gaussian observation model makes likelihoods defined for GANs and GMMNs. MNIST experiments compare two sizes each of VAE, GAN, and GMMN, generally using 16 independent chains and 10000 intermediate distributions, with tabulated test log-likelihoods of approximately 991, 627, and 593 nats for VAE-50, GAN-50, and GMMN-50, respectively, while KDE both underestimates scores and misranks some models; on binary MNIST, encoder-initialized AIS obtains similar estimates with about one-tenth as many intermediate distributions. Training–test gaps indicate less overfitting in the tested GANs and GMMNs than in the VAEs, while approximate posterior reconstructions suggest that the former two omit some fine-grained modes, but BDMC error bounds are validated only on simulated data and do not directly guarantee estimation accuracy on real test data.

## Practical use

The work provides a likelihood-evaluation approach that can be checked for accuracy when comparing generative models. It also shows how training curves and posterior reconstructions can help distinguish estimator bias, encoder overfitting, and omitted modes when designing evaluations.

## Evidence and limitations

Experiments cover only MNIST and selected fully connected architectures, and the fixed spherical Gaussian observation model limits the comparison scope, so scores cannot be compared directly with those using more flexible observation models. The main text states that five of six models have BDMC gaps below 1 nat, but Table 2 lists two models other than GAN-50 slightly above 1 nat; log-likelihood alone also cannot fully assess generation quality.

[Source](https://arxiv.org/pdf/1611.04273)
