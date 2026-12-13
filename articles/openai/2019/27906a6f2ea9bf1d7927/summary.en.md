---
article_id: 27906a6f2ea9bf1d7927
source_content_hash: 205d33efae5990407be754108e89e13e1e016237aaa076cc4a29b52dbd758bf0
source_summary_hash: d95f97d37887d6679ce50ea3d748d62d76d5c3ad41b872859b7dc09b09faf2fa
generated_at: '2026-12-13T13:06:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: as we increase model size, performance first gets worse and then gets
  better
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:07:07+00:00'
  input_hash: afcf270680a5334ece543234c87b839e98107bd57d6e1b8d8cdc7e0c6ac66e9b
---

# Deep Double Descent: Where Bigger Models and More Data Hurt

This report systematically studies the double descent phenomenon in deep learning, where test error first rises and then falls as model size grows. Using ResNet18, 5-layer CNNs, and Transformers on CIFAR-10/100, IWSLT'14, and WMT'14, it demonstrates double descent across three dimensions: model size, training epochs, and sample count. It introduces effective model complexity (EMC, the maximum number of samples a training procedure can fit to near-zero training error) to unify these observations: a test error peak occurs when EMC is near the sample count (the critically parameterized regime), and adding samples shifts the peak rightward, so in some settings increasing data 4.5x worsened test performance. Experiments covered SGD, Adam, data augmentation, and label noise levels; double descent is most pronounced with label noise but peaks also appear without noise (e.g., ResNet and CNN on CIFAR-100, IWSLT'14 Transformer). Training long enough can correct overfitting, optimal early stopping removes most double descent, and ensembles help most in the critical regime.

## Practical use

Helps ML practitioners understand the non-monotonic relationship between model size, training duration, and data volume: near the critically parameterized regime, small changes to the model or training procedure can unexpectedly hurt test performance, early stopping is not always optimal (test error may fall again), and ensembles should be preferred in the critical regime. It also serves as an empirical reference for when the 'more data is always better' heuristic fails.

## Evidence and limitations

The conclusions rest on experimental evidence and a hypothesis (generalized double descent hypothesis); the authors provide no formal definition of 'sufficiently smaller/larger' than the critical regime, use ε=0.1 as a heuristic, and the mechanism is not fully understood. Experiments are limited to the tested datasets, architectures, and optimizers; 'more data hurts' mainly occurs when training to completion without optimal early stopping, and the authors did not observe more data hurting under optimal early stopping. Theory is only established for linear models, with mechanisms in deep networks explained only intuitively.

[Source](https://arxiv.org/pdf/1912.02292)
