# Constitutional Classifiers: Defending against universal jailbreaks

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-02-03

Anthropic describes generating synthetic data from content rules to train input and output classifiers that block jailbreak attacks. In an evaluation on 10,000 synthetic attacks, the protected model's attack success rate fell from 86% to 4.4%, at a 23.7% increase in compute cost. Early prototype red-teaming found no universal jailbreak meeting the ten-question standard, but in a later public demonstration four participants cleared eight gates and one method was judged a universal jailbreak, showing remaining gaps in the defense.

## Practical use

Provides a methodological reference for layered model defenses and illustrates how to separately evaluate attack success rate, refusals of benign requests, compute overhead, and public red-team findings.

## Evidence and limitations

The prototype red-team, automated evaluation, and public demonstration used different models or test conditions and cannot be interpreted as a combined result. The public demonstration focused on chemical weapons questions; results do not prove the system blocks all attacks, and automated scoring has errors.

[Source](https://www.anthropic.com/research/constitutional-classifiers)
