# Transfer from simulation to real world through learning deep inverse dynamics model

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-10-11

The article addresses cases where a simulation-trained policy's state trajectories remain reasonable in the real world, but its specific control actions fail due to differences in friction, contact, mass, or geometry. The method computes the next states the simulated policy is expected to reach, then uses a learned deep inverse dynamics model to select real-world actions that achieve those states, paired with an incremental data collection scheme. According to the official report, its experiments outperformed multiple baselines, including output error control and Gaussian dynamics adaptation.

## Practical use

It offers a reference approach for retaining a simulated policy's state targets while separately adapting real-world control actions, and highlights the data collection step for the inverse dynamics model.

## Evidence and limitations

Applicability depends on the simulated state sequence remaining reasonable in the real world; the summary does not specify robot type, experiment scale, or magnitude of improvement, and model performance is constrained by training data.

[Source](https://openai.com/index/transfer-from-simulation-to-real-world-through-learning-deep-inverse-dynamics-model)
