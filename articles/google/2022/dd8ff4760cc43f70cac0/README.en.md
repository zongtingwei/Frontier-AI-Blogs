# Active Offline Policy Selection (A-OPS)

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-05-06

This DeepMind blog post introduces Active Offline Policy Selection (A-OPS), which picks the best policy among candidates trained by offline RL while minimizing real-environment interactions. The method first scores each policy offline with fitted Q-evaluation (FQE), then jointly models policy returns with a Gaussian process (kernel based on action similarity between policies), and uses Bayesian optimization to prioritize evaluating policies with high predicted performance and high variance. It was validated in dm-control, Atari, simulated, and real robotics; in the real-robot experiment, finding a near-zero-regret policy out of 20 took about the same interaction budget as evaluating two policies under current procedures.

## Practical use

Offers a concrete way to reduce interaction costs of policy evaluation in robotics and other settings where real interaction is expensive; FQE is applied to real-world robotics for the first time and correlates well with ground truth; code and an example dataset are open-sourced on GitHub.

## Evidence and limitations

Validation is limited to the environment families listed; the Gaussian process kernel assumes policies taking similar actions have similar returns, which may fail when policies differ greatly; the exact savings depend on the environment and number of policies.

[Source](https://deepmind.google/blog/active-offline-policy-selection)
