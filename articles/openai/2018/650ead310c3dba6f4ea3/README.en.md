# Learning complex goals with iterated amplification

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-10-22

OpenAI introduces iterated amplification, an AI safety technique that generates training signals without labeled data or reward functions. Humans demonstrate how to decompose a large task into smaller subtasks, and AI trained in previous iterations solves slightly larger tasks whose outputs serve as training signals, iteratively building a system capable of highly composite tasks. The assumption is that humans cannot directly perform or judge the whole task but can identify its components and complete small instances. Experiments on five toy algorithm tasks (e.g., shortest path, union find) showed performance comparable to direct supervised learning, despite using no real labels.

## Practical use

Offers an early method for building training signals from scratch for tasks beyond direct human evaluation; the post explains how it differs from expert iteration and debate and presents comparative experiments across five task types, useful for research on AI safety and indirect supervision.

## Evidence and limitations

The idea is at a very early stage: experiments are limited to simple toy algorithm domains, real humans were not used as training signals (planned for future work), and the goal was to match rather than exceed supervised learning performance. Effectiveness at superhuman-scale real tasks remains unverified.

[Source](https://openai.com/index/learning-complex-goals-with-iterated-amplification)
