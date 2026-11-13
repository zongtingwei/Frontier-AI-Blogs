# Competitive Self-Play

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-10-11

The article describes agents learning complex soccer-like movements in a simulated 3D robot competition through self-play, with each agent trained independently using PPO. Rewards are phased from auxiliary tasks like standing and moving to match outcomes. Emergent behaviors include diving, dodging, feinting, and ball kicking and trapping, and a sumo policy kept its balance when transferred to unseen wind disturbances. To reduce overfitting to a single opponent, training used a diverse opponent pool combining parallel policies and historical policies.

## Practical use

Its approach—using competition to generate training difficulty, gradually removing auxiliary rewards, and mixing in historical opponents—can inform the design of multi-agent skill learning experiments.

## Evidence and limitations

The evidence comes mainly from specific simulated competitions and a single transfer example. Emergence of complex behaviors does not imply general physical competence, and generalization to arbitrary new opponents is not guaranteed.

[Source](https://openai.com/index/competitive-self-play)
