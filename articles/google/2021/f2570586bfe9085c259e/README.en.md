# On the Expressivity of Markov Reward

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-12-01

This blog describes DeepMind's first systematic steps toward testing the Sutton–Littman reward hypothesis: in finite environments, it examines whether three task types—sets of acceptable policies (SOAP), policy orders (PO), and trajectory orders (TO)—can be expressed by a Markov reward function depending only on the same state space. The first main result shows environment-task pairs exist (e.g., 'go all the way around the grid clockwise or counterclockwise') for which no Markov reward function can capture the task; the second gives a procedure that decides whether a given task is expressible and outputs a reward function when one exists.

## Practical use

Clarifies the expressive limits of scalar reward, offering conceptual reference for reward design and theoretical work on the reward hypothesis.

## Evidence and limitations

Results are limited to finite environments, Markov rewards, and specific notions of 'task' and 'expressivity'; the blog notes that generalizing beyond these remains open.

[Source](https://deepmind.google/blog/on-the-expressivity-of-markov-reward)
