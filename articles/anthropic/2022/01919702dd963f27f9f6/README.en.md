# Training a Helpful and Harmless Assistant with Reinforcement Learning from Human Feedback

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-04-12

The research uses preference modeling and reinforcement learning from human feedback (RLHF) to fine-tune language models into helpful and harmless assistants, reporting that this alignment training improved performance on almost all NLP benchmarks tested and remained compatible with specialized training like Python coding and summarization. The study also explored online training that updates the preference model and policy weekly with new human feedback, and found the RL reward is approximately linearly related to the square root of the policy's KL divergence from the initial model.

## Practical use

Provides a research reference for comparing the compatibility of alignment training with specialized capability training and for designing iterative pipelines that continuously collect human feedback.

## Evidence and limitations

The input is a summary only, without specific benchmarks, model sizes, or effect numbers; the reported improvements and the approximate relationship cannot be directly extrapolated to all tasks or training setups.

[Source](https://www.anthropic.com/research/training-a-helpful-and-harmless-assistant-with-reinforcement-learning-from-human-feedback)
