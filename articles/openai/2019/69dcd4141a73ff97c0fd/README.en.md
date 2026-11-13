# Solving Rubik's Cube with a Robot Hand

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-10-15

The article describes transferring a network trained entirely in simulation to a real robot hand, using reinforcement learning for control and the Kociemba algorithm to choose solving moves. Automatic domain randomization (ADR) widens physical and visual parameter variation as learning progresses, letting the system adapt to sim-to-real differences and some unseen perturbations. Per the official report, success rates were 60% on easier scrambles needing 15 face turns and 20% on the hardest scrambles needing 26; systematic analysis of rapid adaptation was done separately in simulation.

## Practical use

Offers an approach to automatic expansion of training distributions for sim-to-real transfer in dexterous manipulation, and shows how to separately assess full-task success, perturbation robustness, and the adaptation process.

## Evidence and limitations

The system can still drop the cube or time out; solving moves come from a dedicated algorithm, so planning cannot be attributed to the neural network alone, and the simulation adaptation experiments do not constitute validation of general robot capability.

[Source](https://openai.com/index/solving-rubiks-cube)
