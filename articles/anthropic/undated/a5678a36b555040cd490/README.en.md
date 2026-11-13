# Circuits Updates - November 2025

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Using 129 binary-choice questions, the article studies the mechanism behind Claude 3.5 Haiku answering incorrectly under harmful-intent prompts: accuracy dropped from 100% to 48.1%, yet internal features mostly still distinguished the correct answer. The study finds that a "refuse and redirect" query feature negatively interacts with harm-detection key features, disrupting answer-selection attention heads and making them attend to the wrong option. Suppressing this refusal feature restored accuracy to 93%, providing interventional evidence for the proposed attention mechanism.

## Practical use

Offers a measurable paradigm for studying refusal versus information-retention behavior, showing how to combine feature analysis, attention interactions, and targeted interventions to separate internal answer representations from output selection mechanisms.

## Evidence and limitations

This is a preliminary study on a single model with a small binary-choice dataset. "Correct answer" features are only proxies for internal judgment; remaining errors, the asymmetry of harm-feature interventions, and the mechanism's training origins are unexplained, and this does not establish complex strategic reasoning by the model.

[Source](https://transformer-circuits.pub/2025/november-update/index.html)
