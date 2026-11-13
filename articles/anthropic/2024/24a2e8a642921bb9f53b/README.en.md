# Claude's Character

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-06-08

The article describes how Claude 3 for the first time added 'character training' to alignment fine-tuning, aiming beyond harm avoidance to cultivate traits like curiosity, openness, thoughtfulness, and honesty, while helping users understand the model's biases and relationship boundaries. Training uses a variant of Constitutional AI in which Claude generates relevant prompts and candidate responses, ranks them itself, and trains a preference model; researchers define the traits and review behavioral changes.

## Practical use

It offers a reference for designing how assistants express values, behave in non-sycophantic ways, and set human-AI relationship boundaries, and shows how synthetic preference data can be combined with manual behavioral checks.

## Evidence and limitations

The article mainly presents design philosophy and training process without quantitative controlled experiments; user feedback that conversations felt more engaging cannot prove character training's independent effect and is not evidence that the model has consciousness.

[Source](https://www.anthropic.com/research/claude-character)
