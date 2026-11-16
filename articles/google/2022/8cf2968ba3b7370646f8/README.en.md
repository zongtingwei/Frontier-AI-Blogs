# Sparrow: training safer dialogue agents with human feedback

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-09-22

The blog introduces Sparrow, a DeepMind research dialogue agent that can search the internet via Google for evidence to inform answers, trained with reinforcement learning from human preference feedback, plus an initial rule set (e.g., no threatening statements, not claiming to be a person) and a separate rule-breaking model. Per study participants, Sparrow gave a plausible, evidence-supported answer 78% of the time on factual questions; under adversarial probing its rule-violation rate was 8%, while the original baseline dialogue model broke rules roughly 3x more often.

## Practical use

Demonstrates a training mechanism combining preference feedback and a rule model to constrain dialogue agent behaviour, useful as a reference for safety alignment research.

## Evidence and limitations

Sparrow is a research proof of concept that still hallucinates facts, goes off-topic, and breaks rules; the rule set is preliminary and the study covered only English, with other languages and cultural contexts unverified.

[Source](https://deepmind.google/blog/building-safer-dialogue-agents)
