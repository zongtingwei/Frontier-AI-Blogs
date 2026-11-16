# Noisy Networks for Exploration

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/583638121c46ec864d94be8373175aadf429c402508efcccbb762afd27ac76dd.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The paper proposes NoisyNet, which parameterizes linear-layer weights and biases as μ + σε, with the noise variance σ as a learnable parameter optimized jointly with the rest of the network via the reinforcement learning loss, replacing hand-tuned exploration heuristics (ε-greedy, entropy bonuses) with learned parameter-space noise. It supports independent and factorized Gaussians: DQN/Dueling use factorized noise with parameters resampled after each optimization step, while A3C uses independent noise held fixed over the roll-out for on-policy consistency, with the entropy bonus removed. On 57 Atari games, median human-normalized scores improved versus baselines: NoisyNet-DQN by 48% (83→123), NoisyNet-Dueling by 30% (132→172), and NoisyNet-A3C by 18% (80→94), with some games (e.g., Beam rider, Asteroids, Freeway) rising from below-human to above-human performance at small computational cost. Analysis shows noise parameters in the last layer decrease during training but not necessarily in the penultimate layer, suggesting NoisyNet learns problem-specific exploration strategies rather than a fixed schedule.

## Practical use

Useful for understanding parameter-space noise as an exploration mechanism in deep RL, including the noisy linear layer formula, trade-offs between the two noise distributions, initialization settings (σ=0.017; factorized σ0=0.5), and concrete modifications for DQN, Dueling, and A3C. Complete pseudocode is provided, making it easy to replace ε-greedy or entropy bonuses in existing deep RL algorithms.

## Evidence and limitations

Results are limited to 57 Atari games with 3 seeds per configuration and are not validated in other environments. The gains may partly come from effects of the modified loss on optimization, and the exploration versus optimization effects are not rigorously separated; suggested extensions to DDPG, TRPO, C51, and LSTMs are only outlook, with no experimental evidence.

[Source](https://arxiv.org/pdf/1706.10295)
