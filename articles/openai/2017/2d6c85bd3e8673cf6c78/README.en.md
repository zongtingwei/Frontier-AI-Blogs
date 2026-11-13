# Generalizing from simulation

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-10-19

The article describes deploying robot controllers trained entirely in simulation onto physical robots, which use closed-loop feedback to handle environmental variation in simple tasks. Domain randomization covers 95 dynamics properties such as mass, friction, latency, and noise, combined with an LSTM for puck pushing; another approach combines HER, visual domain randomization, and asymmetric actor-critic for image-based control. OpenAI also reported that domain randomization makes training roughly three times slower, and image-based training roughly five to ten times slower than state-based input.

## Practical use

Readers can reference its combination of methods for the sim-to-real gap, sparse rewards, and partial observability, and factor the extra training costs into experiment planning.

## Evidence and limitations

The evidence is limited to the simple robot tasks in the article; general-purpose robotics remains an open research direction, and a few real-world self-calibration routes do not amount to demonstrated general capability.

[Source](https://openai.com/index/generalizing-from-simulation)
