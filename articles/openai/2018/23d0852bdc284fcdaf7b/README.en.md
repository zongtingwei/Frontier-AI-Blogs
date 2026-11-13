# FFJORD: Scalable Reversible Generative Models Through Continuous Dynamics

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/8c1cde6ce5101c980ecb028e8917672c69161b6b5229ec02f1cbeb9a4f46fa03.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-10-22

FFJORD uses a neural-network-defined ordinary differential equation to continuously transform a simple base distribution into a data distribution; Hutchinson's stochastic trace estimator and vector–Jacobian products make trace-computation cost linear in input dimension, while adaptive numerical integration and adjoint-method training reduce architectural restrictions, with noise held fixed within each solve to keep the dynamics deterministic. Across five tabular datasets, MNIST, CIFAR10, and four variational-autoencoder tasks, it outperforms the compared reversible models on all tabular density-estimation benchmarks, although some autoregressive models perform better; its multiscale image models achieve negative log-likelihoods of 0.99 and 3.40 bits/dim versus Glow's 1.05 and 3.35, reportedly using fewer than 2% of Glow's parameters, and it achieves the lowest mean negative ELBO on all four variational-inference tasks. These results carry computational costs: overall runtime is slower than competing methods and solver evaluations increase during training; testing uses exact traces except for the two image-density tasks, which retain stochastic estimation, so theoretically unbiased log-density estimation must be distinguished from numerical integration error.

## Practical use

The work explains how continuous normalizing flows combine density computation with reversible sampling and provides methodological references for tabular density estimation, image generation, and variational-posterior design. Experiments with bottlenecks, multiscale architectures, and solver tolerances help assess trade-offs among accuracy, parameter count, and computation time.

## Evidence and limitations

Evidence is limited to the reported datasets and comparators and does not establish superiority across all generative tasks; fewer parameters do not imply faster execution. General-purpose solvers are mainly suitable for efficiently solvable nonstiff dynamics, overly loose tolerances introduce training bias, and the bottleneck trick accelerates convergence only under some noise settings.

[Source](https://arxiv.org/pdf/1810.01367)
