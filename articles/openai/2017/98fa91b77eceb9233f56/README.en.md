# Learning from Human Preferences

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-06-13

The article describes a reinforcement learning approach developed with DeepMind's safety team: humans compare pairs of behaviors, a reward function is learned from these preferences, and the policy is improved with RL while the agent keeps querying uncertain behavior pairs. OpenAI reports that the simulated backflip task needed only about 900 bits of feedback and under an hour of human evaluation time, though the policy accumulated roughly 70 hours of simulated experience; the method was also tested on simulated robotics and Atari tasks.

## Practical use

Offers a way to learn goals for tasks where rewards are hard to specify but behavior quality is easy to judge, and shows how ongoing preference feedback can correct the reward model.

## Evidence and limitations

Results come from simulated environments, and small amounts of human feedback do not mean small amounts of training experience. Performance depends on evaluator judgments, and agents can exploit visual misdirection to make failing behaviors appear to meet the goal.

[Source](https://openai.com/index/learning-from-human-preferences)
