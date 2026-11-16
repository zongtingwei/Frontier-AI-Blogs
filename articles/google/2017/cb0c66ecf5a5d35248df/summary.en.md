---
article_id: cb0c66ecf5a5d35248df
source_content_hash: 56f1b51c2849c188fdd095bc2bf50b7c3acaf7472d09a58de7f0dbe370c1c6ed
source_summary_hash: 3bba2875e84d1c4a68965c0aa3961735611afbf615441ae256288c0431860a80
generated_at: '2026-11-16T11:05:55+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: it uses information from the rest of the population to refine the hyperparameters
  and direct computational resources to models which show promise
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:55+00:00'
  input_hash: 90a149c94e53e4eea1f14820299bf9c9d87058b457c23c7dfefc7fb202093dd2
---

# Population Based Training of neural networks: online hyperparameter adaptation during parallel training

The blog introduces Population Based Training (PBT): like random search it trains many networks in parallel, but workers periodically exploit information from the population (copying model parameters from better performers) and explore new hyperparameters by random perturbation, adapting hyperparameters during training without restarting. According to the official report, PBT stabilised training and beat state-of-the-art baselines on DeepMind Lab, Atari and StarCraft II RL tasks; for GAN training it raised the CIFAR-10 Inception Score from 6.45 to 6.9; and for a Google machine translation network it automatically found hyperparameter schedules matching or exceeding hand-tuned performance in the time of a single training run.

## Practical use

Explains an online hyperparameter optimisation method with no computational overhead and easy integration into existing pipelines, with concrete results on RL, GANs and machine translation; useful for training workflow design.

## Evidence and limitations

Performance figures come from the paper and self-reported results (arXiv:1711.09846), limited to the tested tasks and baselines; the machine translation claim of matching or exceeding existing performance is the authors' statement without public benchmark detail.

[Source](https://deepmind.google/blog/population-based-training-of-neural-networks)
