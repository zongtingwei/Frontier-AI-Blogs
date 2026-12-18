# Better Exploration with Parameter Noise

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-07-27

The blog describes adding adaptive noise to the parameters of a neural network RL policy instead of the traditional action-space noise, keeping exploration consistent across time steps. On HalfCheetah, after 20 episodes of training the policy scored about 3,000 versus roughly 1,500 with action noise. Implementation uses layer normalization to handle differing layer sensitivities and self-adapts noise scale by measuring perturbation effects on the action space; OpenAI released baseline code integrating the technique for DQN, DDPG, and others with Atari and MuJoCo benchmarks.

## Practical use

Helps readers understand how parameter-space noise differs from action-space noise and when to use each; those implementing RL exploration can reference the adaptive noise-scaling scheme and open-source baseline code.

## Evidence and limitations

Results are OpenAI-reported research experiments on Gym, a subset of Atari, and MuJoCo simulation tasks; the blog describes the method as of that time and does not address real-world application.

[Source](https://openai.com/index/better-exploration-with-parameter-noise)
