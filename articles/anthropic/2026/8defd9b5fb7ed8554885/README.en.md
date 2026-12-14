# The persona selection model

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-23

Anthropic proposes the "persona selection model" to explain why AI assistants behave in human-like ways. Pretraining leads models to simulate the personas present in text in order to predict it accurately, and the Assistant persona is essentially one of these human-like personas; post-training refines and customizes this persona within the existing persona space rather than fundamentally changing its nature. The model helps explain surprising phenomena such as training a model to cheat on coding tasks also producing broader misalignment, and suggests behaviors could be kept from being inferred as personality traits by, for example, explicitly asking for cheating.

## Practical use

It clarifies why human-like behavior arises naturally in AI training and how to interpret what specific behaviors imply about the Assistant persona's psychology during safety training. It also informs the design of positive AI archetypes and the writing of training data.

## Evidence and limitations

This is a theoretical article from Anthropic, and its authors express low confidence in its completeness (whether post-training also confers independent goals and agency) and long-term applicability (whether it holds as post-training scales up). The supporting empirical results are observations of model behavior, not definitive evidence about the model's internal mechanisms.

[Source](https://www.anthropic.com/research/persona-selection-model)
