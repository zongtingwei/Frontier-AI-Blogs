# Gathering human feedback

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-08-03

The article introduces the then-open-sourced RL-Teacher, which trains agents using occasional human feedback, targeting reinforcement learning problems where rewards are hard to specify by hand. The system includes a reward predictor trained on human preferences, a sample agent that learns from the predicted reward, and a web app for collecting feedback, with three algorithms including PPO pre-integrated. The article states the system is under a thousand lines of Python code excluding the agent, and provides project documentation.

## Practical use

It helps readers understand how human feedback connects reward modeling with policy training, and offers a module breakdown for building small feedback-collection experiments.

## Evidence and limitations

This is a tool release announcement, with no data on feedback sample requirements, performance comparisons, or safety validation; being motivated by safe AI does not mean the system has been proven safe.

[Source](https://openai.com/index/gathering-human-feedback)
