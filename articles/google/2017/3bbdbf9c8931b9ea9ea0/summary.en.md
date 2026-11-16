---
article_id: 3bbdbf9c8931b9ea9ea0
source_content_hash: 7590794ca95e74c9cb3a51e33e399c283d8c95fe0ed8629c822364f06beaf9e2
source_summary_hash: 40b593b52836d5339ae6bb96764bbe88faff69fe017a3d2fcb80f634724c9427
generated_at: '2026-11-16T15:50:51+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We use population sizes between 10 and 80, where each member of the
  population is itself a distributed
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:39+00:00'
  input_hash: 697df5e22395fa36640bec63b62b3df764eca135d405795bc7758b1d89e83b6f
---

# Population Based Training of Neural Networks

Population Based Training (PBT) is an asynchronous population-based algorithm that jointly optimizes model weights and hyperparameters under a fixed compute budget. Each member periodically exploits (copies weights and hyperparameters from better-performing members, via t-test or truncation selection) and explores (perturbing hyperparameters by factors like 1.2/0.8 or resampling), automatically discovering hyperparameter schedules rather than fixed values. Experiments: UNREAL on DeepMind Lab with 40 members raised average human-normalized score from 93% to 106%; FuN on 4 Atari games from 147% to 181%; A3C on StarCraft II from 36% to 39%; a Transformer on WMT 2014 English-German with 32 members directly optimizing BLEU improved validation from 23.71 to 24.23 and test from 22.30 to 22.65; a WGAN-GP with DCGAN-style architecture trained on CIFAR improved CIFAR Inception score from 6.39 to 6.80 (corresponding ImageNet Inception score from 6.45 to 6.89). Ablations show populations under 10 have high variance and poor results, while 20-40 suffice; gains come from combining hyperparameter adaptation with model selection.

## Practical use

Useful for understanding how to jointly tune weights and hyperparameters online within a parallel training framework with minimal changes; the report gives concrete settings (population sizes, exploit/exploit strategies, ready thresholds, metrics) and implementation details (shared data store, checkpoint resumption), directly informing distributed hyperparameter tuning system design; Section 4.4's design-space analysis guides practical configuration.

## Evidence and limitations

Results reflect the report's experimental settings at the time: RL results are best-member averages on specific games/levels; machine translation uses a reduced-batch-size Transformer base single-GPU setup (not then state-of-the-art); GAN results are limited to a DCGAN-style architecture on CIFAR measured only by Inception score without human quality assessment. PBT is inherently greedy and small populations risk local optima; all gains are empirical comparisons under these conditions without broader cross-task validation.

[Source](https://arxiv.org/pdf/1711.09846)
