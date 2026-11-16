# DeepMind accelerates research with JAX and modular tools

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-12-04

The blog describes JAX's NumPy-style API, automatic differentiation, vmap and pmap vectorization and data parallelism, and XLA just-in-time compilation for GPUs and Cloud TPUs. DeepMind's modular, independently adoptable open-source ecosystem at the time comprised Haiku for neural networks, Optax for composable optimizers, RLax for reinforcement-learning components, Chex for testing, and Jraph for graph neural networks. The authors said these tools supported rapid experimentation, code reuse, and scaling across accelerators.

## Practical use

Researchers can select differentiation, parallelism, optimization, testing, or graph components without adopting an entire framework; the modular and incremental-adoption principles also inform reusable research-code design.

## Evidence and limitations

This is an account of the team's experience, without controlled benchmarks of speed, accuracy, or competing frameworks, and adoption details are historical. RLax is explicitly not a complete agent-deployment framework; Acme is cited as a full framework built on its components.

[Source](https://deepmind.google/blog/using-jax-to-accelerate-our-research)
