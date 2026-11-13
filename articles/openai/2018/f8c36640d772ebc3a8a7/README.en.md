# Variance reduction for policy gradient with action-dependent factorized baselines

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-03-20

Addressing the high variance of policy gradient estimates in long-horizon or high-dimensional action spaces, this work proposes action-dependent baselines exploiting the structure of the stochastic policy, remaining unbiased without extra assumptions on the MDP. Through theoretical analysis and numerical experiments, the authors report faster learning on standard benchmarks, hand manipulation, and synthetic tasks, including a 2000-dimensional target-matching task beyond the 2D and 1000-dimensional cases. The approach can extend to partially observable and multi-agent tasks.

## Practical use

A reference for designing gradient estimators in high-dimensional control, focusing on using policy factorization structure to add baseline information while controlling estimator bias.

## Evidence and limitations

The page provides only an abstract, without formulas, specific policy decomposition conditions, control data, or magnitudes of speedup. The 2000-dimensional result comes from a synthetic task and should not be treated as real-robot validation.

[Source](https://openai.com/index/variance-reduction-for-policy-gradient-with-action-dependent-factorized-baselines)
