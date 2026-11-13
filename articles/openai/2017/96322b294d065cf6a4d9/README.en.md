# Better exploration with parameter noise

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-07-27

The article introduces adding adaptive noise to policy network parameters to produce exploration behavior that is more consistent over time while still observation-dependent. The method uses layer normalization to handle differing perturbation sensitivity across layers and adjusts noise scale based on magnitude of change in action space; according to OpenAI's reported results, after 20 epochs of HalfCheetah training the parameter-noise policy scored about 3,000 versus roughly 1,500 for traditional action noise. The article also notes that upon re-running experiments, DQN's separate policy output head proved unnecessary, simplifying the implementation.

## Practical use

Provides a comparable implementation approach for exploration mechanisms in reinforcement learning, and reminds researchers to verify through re-testing so as to eliminate unnecessary structures added because of earlier defects.

## Evidence and limitations

The performance results come from the listed Atari and MuJoCo experiments and cannot be assumed to generalize; cross-time consistency is the authors' explanation of the benefit mechanism, not a strict causal proof.

[Source](https://openai.com/index/better-exploration-with-parameter-noise)
