# Claude's Constitution: Principles and Training Methods of Constitutional AI

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-05-09

The blog introduces Anthropic's Constitutional AI (CAI) method, which replaces large-scale human feedback with an explicit set of 'constitution' principles to guide model values. Training has two stages: the model first critiques and revises its own responses against the principles, then is refined with reinforcement learning using AI feedback based on those principles. Anthropic reports that CAI training improved both harmlessness and helpfulness over RLHF, that the model responded more appropriately to adversarial inputs without being evasive, and that harmlessness training relied entirely on AI supervision without human harmlessness data. The constitution's principles draw on the Universal Declaration of Human Rights, Apple's terms of service, DeepMind's Sparrow principles, non-Western perspectives, and Anthropic's own research; the blog lists all principles in full.

## Practical use

Readers can learn CAI's two-stage training pipeline, the concrete sources and design lessons for the principles (e.g., short principles generalize better, and principles can be added to curb preachy behavior), plus the complete principle list—useful for anyone studying AI value alignment, scalable oversight, and behavior-tuning methods.

## Evidence and limitations

The content reflects the methods and Claude version at publication, and Anthropic explicitly states the constitution is not final and will keep evolving; the performance claims are Anthropic's own reported tests, not independent evaluation. The constitution cannot solve all problems—boundary judgments remain contested, and principle selection reflects the designers' own trade-offs.

[Source](https://www.anthropic.com/news/claudes-constitution)
