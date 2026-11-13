# POLO: Combining Online Planning, Offline Value Learning, and Exploration for Control

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/730cf5f2040d99e910e3ac287caff813db7945346110ecaaf9d1016f57cd3e72.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2019-01-28

Assuming an accurate internal dynamics model, POLO combines online model predictive control, offline value-function learning, and uncertainty-driven exploration: value estimates provide terminal planning rewards, multistep trajectory optimization generates learning targets from replay-buffer states, and value-network ensembles with randomized priors and optimistic aggregation guide temporally coherent exploration. The theoretical analysis shows that, under the relevant optimization conditions, multistep planning can reduce the effects of value-approximation errors and multistep Bellman updates can accelerate information propagation; in experiments, 32-step planning covers more of a reward-free two-dimensional environment than stepwise random exploration or one-step decisions, while learned terminal values outperform pure controllers with the same planning horizon on humanoid get-up and in-hand object reorientation tasks, and longer target-generation horizons reduce required environment interactions. The reported humanoid task uses 12,000 simulation steps, equivalent to 96 seconds of environment experience, but requires 24 CPU-core hours of computation, supporting improved control-learning efficiency with an accurate known model without demonstrating physical-robot learning in 96 seconds of wall-clock time or resolving dynamics-model mismatch.

## Practical use

POLO offers a continuous-control research baseline for settings with reliable simulation models, allowing separate tests of terminal values, planning horizons, multistep learning targets, and ensemble-based exploration. It also helps distinguish environment sample efficiency from actual computational cost.

## Evidence and limitations

The main evidence comes from simulation with accurate internal dynamics and cannot be directly extended to physical robots or settings with unknown models. The theoretical bounds depend on the relevant planning-optimization conditions and, for general stochastic systems, require optimization over feedback policies; local numerical solutions do not automatically satisfy these bounds, and resource comparisons with model-free methods involve different assumptions.

[Source](https://arxiv.org/pdf/1811.01848)
