# NEVIS’22: A Continual Visual Learning Benchmark with 106 Tasks

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-11-22

NEVIS’22 organises data randomly sampled from publications at major computer-vision conferences over three decades into 106 chronologically ordered supervised classification tasks, with an evaluation protocol, initial baselines, and open-source code. It evaluates both error rate and computation measured in floating-point operations, testing whether models can reuse knowledge to learn later tasks more efficiently. Initial experiments indicate that transfer learning and carefully designed fine-tuning, particularly with large pretrained models, offer competitive accuracy-efficiency trade-offs.

## Practical use

It provides a reproducible environment with chronologically accumulating tasks for comparing knowledge transfer, downstream error, and computational cost in continual learning, supported by reusable baselines and code.

## Evidence and limitations

The benchmark covers only sampled visual-classification tasks, and its ordering reflects historical research interests rather than open-world continual learning. Floating-point operations are not equivalent to latency or energy use, and the fine-tuning findings from initial experiments cannot be generalised to every architecture or task.

[Source](https://deepmind.google/blog/benchmarking-the-next-generation-of-never-ending-learners)
