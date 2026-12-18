# OpenAI Gym Beta

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-04-27

The post introduces the OpenAI Gym beta, a toolkit for developing and comparing reinforcement learning algorithms, with environments ranging from simulated robots to Atari games plus a site for comparing and reproducing results. The initial environment set includes classic control, toy text, algorithmic tasks, Atari games, 9x9 and 19x19 Go against the fixed Pachi opponent, and 2D and 3D robotics using the MuJoCo physics engine. Environments carry version numbers (e.g., Hopper-v0) that are incremented on changes to keep results comparable; the toolkit works with algorithms written in any framework such as TensorFlow or Theano, with environments written in Python.

## Practical use

Readers can learn the environment categories, versioning scheme, and evaluation upload workflow as they existed at launch, follow the tutorial or reproduce others' results, and understand the background problem of reinforcement learning lacking unified benchmarks and standardized environments.

## Evidence and limitations

The content is the official introduction at beta launch; the environment set, partners (NVIDIA, Nervana, AWS), and plans reflect that time and may have changed since. MuJoCo is proprietary software requiring a license, and evaluations have no traditional leaderboard, emphasizing algorithm generality over scores.

[Source](https://openai.com/index/openai-gym-beta)
