---
article_id: 23d0852bdc284fcdaf7b
source_content_hash: 376501a472c79f5d6964b5018f599df7c6f65f58459c568798a61763ff38665f
source_summary_hash: e27bb65a01f39d32f049eb38bace1a10e48976009671f1bbe5c3987411b81dd3
generated_at: '2026-11-13T15:53:26+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we construct an unbiased estimate of the log-density with O(D) cost,
  allowing completely
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:09+00:00'
  input_hash: 909c091d240fd7a7d38c9613e262f8b9f72f1e3c21682486eec78e986415a00b
---

# FFJORD: Scalable Reversible Generative Models Through Continuous Dynamics

FFJORD uses a neural-network-defined ordinary differential equation to continuously transform a simple base distribution into a data distribution; Hutchinson's stochastic trace estimator and vector–Jacobian products make trace-computation cost linear in input dimension, while adaptive numerical integration and adjoint-method training reduce architectural restrictions, with noise held fixed within each solve to keep the dynamics deterministic. Across five tabular datasets, MNIST, CIFAR10, and four variational-autoencoder tasks, it outperforms the compared reversible models on all tabular density-estimation benchmarks, although some autoregressive models perform better; its multiscale image models achieve negative log-likelihoods of 0.99 and 3.40 bits/dim versus Glow's 1.05 and 3.35, reportedly using fewer than 2% of Glow's parameters, and it achieves the lowest mean negative ELBO on all four variational-inference tasks. These results carry computational costs: overall runtime is slower than competing methods and solver evaluations increase during training; testing uses exact traces except for the two image-density tasks, which retain stochastic estimation, so theoretically unbiased log-density estimation must be distinguished from numerical integration error.

## Practical use

The work explains how continuous normalizing flows combine density computation with reversible sampling and provides methodological references for tabular density estimation, image generation, and variational-posterior design. Experiments with bottlenecks, multiscale architectures, and solver tolerances help assess trade-offs among accuracy, parameter count, and computation time.

## Evidence and limitations

Evidence is limited to the reported datasets and comparators and does not establish superiority across all generative tasks; fewer parameters do not imply faster execution. General-purpose solvers are mainly suitable for efficiently solvable nonstiff dynamics, overly loose tolerances introduce training bias, and the bottleneck trick accelerates convergence only under some noise settings.

[Source](https://arxiv.org/pdf/1810.01367)
