# Asymmetric actor critic for image-based robot learning

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-10-18

The abstract proposes asymmetric actor-critic training: the critic uses the full simulator state while the actor receives only rendered RGBD images, exploiting extra simulator information to train policies for partially observable control. The paper reports significant performance improvements across several simulated tasks and, combined with domain randomization, physical robot experiments on grasping, pushing, and moving blocks; no real-world data was used during training for transfer.

## Practical use

It offers a design reference for visual control: use full state during training and rely only on images at deployment, useful for planning sim-to-real transfer experiments.

## Evidence and limitations

The page provides only an abstract, without success rates, task scale, or control details; not training on real data does not guarantee transfer to all real environments.

[Source](https://openai.com/index/asymmetric-actor-critic-for-image-based-robot-learning)
