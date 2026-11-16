---
article_id: 30a8e6d1578ca17fe98e
source_content_hash: 0b66d7babe795af84f8072ab59d6413c85dea2548751101c99323f7753bdc42e
source_summary_hash: 50337e6edef5e676764c017b014e612de877fe26b0aa409b2b3b68dda4fea513
generated_at: '2026-11-16T15:52:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'We suggest a simple recipe: (1) use a proper scoring rule as the training
  criterion'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:38+00:00'
  input_hash: 2126d7a837ffb696095f1b5ef8fbf8c17f89f1800bbdf896099fbdb15255ab08
---

# Simple and Scalable Predictive Uncertainty Estimation using Deep Ensembles

The paper proposes Deep Ensembles: train probabilistic neural networks using a proper scoring rule (e.g., negative log-likelihood), with regression models outputting mean and variance and classifiers outputting probability distributions. Adversarial training (fast gradient sign, epsilon at 1% of input range) smooths predictions, and M randomly initialized networks (M=5 recommended, trained on all data since bagging hurt performance) form an ensemble whose member outputs are uniformly mixed at prediction time. On 10 UCI regression benchmarks, NLL matches or beats PBP and MC-dropout (e.g., Naval propulsion NLL of -5.63 vs -3.80 for MC-dropout); on MNIST and SVHN the ensemble surpasses MC-dropout on error, NLL, and Brier score; on ImageNet, raising M from 1 to 10 cut Top-1 error from 22.166% to 18.675% and NLL from 0.959 to 0.789. Out-of-distribution tests (MNIST→NotMNIST, SVHN→CIFAR-10, ImageNet dog/non-dog split) show higher entropy on unseen classes, whereas MC-dropout produced overconfident wrong predictions. The paper notes adversarial training does not help on all datasets and metrics.

## Practical use

Offers a simple, easily parallelized, nearly hyperparameter-free non-Bayesian baseline for applications needing predictive uncertainty (e.g., human-in-the-loop decision systems); its evaluation protocol (calibration, Brier score, out-of-distribution entropy, confidence-accuracy curves) serves as a benchmark for comparing uncertainty methods. The appendix analysis that ensemble empirical MSE variance underestimates uncertainty (80% prediction intervals covering only 20% of observations) is directly useful for regression practice.

## Evidence and limitations

Results are limited to the reported benchmarks and settings (UCI regression, MNIST, SVHN, single-crop ImageNet) and do not guarantee applicability elsewhere. Adversarial training's benefit diminishes with ensemble size and is not always necessary; ImageNet experiments excluded adversarial training due to compute limits; NLL gains can trade off slightly worse RMSE; the findings come from a 2017 NIPS paper and comparisons to MC-dropout and PBP reflect conditions at that time.

[Source](https://arxiv.org/pdf/1612.01474)
