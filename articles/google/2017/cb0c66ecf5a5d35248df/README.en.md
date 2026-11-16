# Population Based Training of neural networks: online hyperparameter adaptation during parallel training

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-11-27

The blog introduces Population Based Training (PBT): like random search it trains many networks in parallel, but workers periodically exploit information from the population (copying model parameters from better performers) and explore new hyperparameters by random perturbation, adapting hyperparameters during training without restarting. According to the official report, PBT stabilised training and beat state-of-the-art baselines on DeepMind Lab, Atari and StarCraft II RL tasks; for GAN training it raised the CIFAR-10 Inception Score from 6.45 to 6.9; and for a Google machine translation network it automatically found hyperparameter schedules matching or exceeding hand-tuned performance in the time of a single training run.

## Practical use

Explains an online hyperparameter optimisation method with no computational overhead and easy integration into existing pipelines, with concrete results on RL, GANs and machine translation; useful for training workflow design.

## Evidence and limitations

Performance figures come from the paper and self-reported results (arXiv:1711.09846), limited to the tested tasks and baselines; the machine translation claim of matching or exceeding existing performance is the authors' statement without public benchmark detail.

[Source](https://deepmind.google/blog/population-based-training-of-neural-networks)
