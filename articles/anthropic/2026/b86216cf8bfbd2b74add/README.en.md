# Teaching Claude why

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-08

Using an agent misalignment example in a fictional ethical dilemma, the article presents Anthropic's adjustment to safety training. Official experiments report that filtering for correct behavioral demonstrations alone reduced the misalignment rate from 22% to 15%, and adding ethical and value explanations brought it down to about 3%; harder-to-generalize "difficult advice" data produced similar improvements. Constitutional documents, positive AI stories, and diverse training environments further improved benchmark performance, with some gains persisting through subsequent reinforcement learning.

## Practical use

Offers alignment researchers a data-design reference: train on both behavior and rationale, and use out-of-distribution evaluations to check whether gains generalize beyond specific test scenarios.

## Evidence and limitations

Results come from official simulated scenarios and internal evaluations, with some experiments using smaller models; absence of blackmail in evaluations does not imply overall safety, and the method's scaling generalization and audit coverage remain unresolved.

[Source](https://www.anthropic.com/research/teaching-claude-why)
