# Proximal Policy Optimization

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-07-20

This post announces OpenAI's release of Proximal Policy Optimization (PPO), a family of policy gradient reinforcement learning algorithms. According to OpenAI, PPO is simpler to implement and tune than ACER and TRPO while performing comparably or better, and the post introduces a new variant that replaces the KL penalty with a clipped-ratio objective function. At the time of writing, PPO had become OpenAI's default RL algorithm, and the release includes MPI-based parallel implementations of PPO and TRPO, a GPU-based PPO2 (roughly 3x faster on Atari), and an ACER implementation.

## Practical use

Helps readers understand PPO's design motivation, its trade-offs versus TRPO/ACER, and the functionality and appropriate use cases of the baselines codebase at the time (PPO, PPO2, ACER, TRPO), plus Roboschool pretrained policies.

## Evidence and limitations

The performance comparisons are OpenAI's own reported results, and the ~3x PPO2 speedup applies only to the Atari baseline implementations of that time. The claimed results for the new objective variant (best on continuous control, close to ACER on Atari) reflect testing at that time and do not represent the current state of the software.

[Source](https://openai.com/index/openai-baselines-ppo)
