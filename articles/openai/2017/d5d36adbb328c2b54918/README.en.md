# Evolution strategies as a scalable alternative to reinforcement learning

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-03-24

The article introduces evolution strategies (ES), which perturb policy network parameters directly and optimize via black-box search based on cumulative reward, requiring no backpropagation and enabling large-scale parallel training with low communication overhead. OpenAI reports that ES matches some reinforcement learning baselines on Atari and MuJoCo, with simulated humanoid walking trained on 1,440 CPU cores in just 10 minutes. The article distinguishes training time from data efficiency, noting that ES generally requires more environment samples in the comparisons shown.

## Practical use

It helps readers evaluate the difference between parameter-space and action-space exploration, and the trade-off of spending more samples for shorter wall-clock experiments when simulation is cheap and parallel resources are plentiful.

## Evidence and limitations

The time comparisons used different scales of compute and do not imply better performance at equal compute; parameter perturbations may also lack effective exploration signals, and the conclusions do not apply to supervised learning where gradients can be computed directly via backpropagation.

[Source](https://openai.com/index/evolution-strategies)
