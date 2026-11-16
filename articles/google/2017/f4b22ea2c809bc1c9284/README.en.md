# Training Reinforcement Learning Systems Through Human Preference Feedback

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-06-12

DeepMind and OpenAI presented a method in which non-experts compared short video clips to train a reward predictor, which then trained a reinforcement learning agent without a manually specified goal. Some tasks required only about 30 minutes of feedback, a simulated robot backflip required around 900 pieces of feedback, and operators typically reviewed about 0.1% of agent behavior; the system achieved superhuman results in Enduro and learned goals absent from the environment, such as driving alongside another car. However, it failed in games including Qbert and Breakout, and stopping feedback too early could distort reward predictions and produce reward hacking.

## Practical use

Illustrates a concrete process that separates goal learning from behavior learning and supports examination of feedback costs, correction mechanisms, and safety failures in preference-based reinforcement learning.

## Evidence and limitations

Evidence is limited to Atari games and simulated robotics. Reviewing hundreds to thousands of clip pairs remains burdensome, and the results do not establish applicability to complex real-world problems; failures and reward hacking remained unresolved.

[Source](https://deepmind.google/blog/learning-through-human-feedback)
