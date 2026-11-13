# FFJORD: Free-form continuous dynamics for scalable reversible generative models

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-10-02

The work proposes FFJORD, which uses ordinary differential equations to define continuous-time invertible transformations, replacing determinant computation with the trace of the Jacobian and using Hutchinson's trace estimator for a scalable unbiased estimate of the log-density. This permits neural networks free of those structural constraints and supports single-forward-pass sampling. The authors report state-of-the-art results at the time in high-dimensional density estimation, image generation, and variational inference among exact-likelihood methods with efficient sampling.

## Practical use

Serves as an entry point for understanding continuous-time invertible generative models and for using stochastic trace estimation to reduce structural constraints on density computation.

## Evidence and limitations

The supplied content is only an abstract, with no datasets, metric values, or computational costs; the leading-results claim is limited to the comparison categories described, and an unbiased estimator does not mean individual estimates have no error.

[Source](https://openai.com/index/ffjord)
