# Imitating Interactive Intelligence: Language and Action Agents in the Playroom

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-12-11

DeepMind built a randomized virtual Playroom where agents move, manipulate objects, and converse, collecting more than a year of real-time human-to-human interactions. Training combined behavioral cloning, inverse reinforcement learning to infer rewards, forward reinforcement learning, auxiliary representation learning, and interactive self-play between setters and solvers. In human evaluations, random agents succeeded about 0% of the time, behavioral cloning alone about 10–20%, and agents using the combined methods performed best.

## Practical use

The work supports research on grounded instructions, question answering, reward modeling, and human-agent evaluation, while offering a framework for generating tasks through language and diagnosing agent capabilities.

## Evidence and limitations

Evidence is limited to the simulated Playroom and human judgments; language tasks are ambiguous and lack a simple win-loss criterion. Agents still failed many tasks, and applicability to complex real-world environments was not empirically established.

[Source](https://deepmind.google/blog/imitating-interactive-intelligence)
