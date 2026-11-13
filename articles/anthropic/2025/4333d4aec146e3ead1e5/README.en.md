# Measuring political bias in Claude

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-13

Anthropic describes promoting even-handed treatment of political views via system prompts and character-trait training, and released an automated paired-prompt evaluation comparing responses on opposite sides of the same topic for depth, counterargument presentation, and refusals. The evaluation covered six models, 150 topics, and 1,350 prompt pairs, with reported even-handedness scores of 95% for Opus 4.1 and 94% for Sonnet 4.5. Most grading was done by Sonnet 4.5, with spot checks of other models' grading showing broadly consistent results.

## Practical use

The public dataset and grading prompts allow researchers to reproduce the work, breaking political bias into checkable dimensions such as answer asymmetry, counterargument presentation, and refusals.

## Evidence and limitations

Results mainly apply to single-turn interactions on US political topics; model configurations and system prompts were not fully consistent, and automated grading and metric choices may affect rankings, so the results do not establish bias-free behavior across all political contexts.

[Source](https://www.anthropic.com/research/political-even-handedness)
