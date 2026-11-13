# #Exploration: A study of count-based exploration for deep reinforcement learning

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-11-15

The study maps high-dimensional or continuous states to hash codes, counts visits in a hash table, and uses the counts to compute exploration bonuses, making classic count-based exploration applicable to deep RL. The authors report that simple hashing already performs well on several hard tasks, and that learned, domain-relevant hashing can further improve results. Their analysis stresses the importance of hash granularity and task relevance, and claims the approach approaches the then state of the art on continuous control and Atari tasks.

## Practical use

It offers a structurally simple baseline idea for exploration in high-dimensional environments and highlights what matters when designing state-aggregation representations.

## Evidence and limitations

The summary does not provide specific hash implementations, comparison scores, or statistics. Results depend on the quality of the state mapping, and the near-optimal guarantees of count-based methods in small discrete MDPs do not carry over directly.

[Source](https://openai.com/index/exploration)
