# Constitutional AI: Harmlessness from AI Feedback

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-12-15

The research summary describes Constitutional AI, a method where a list of human-provided principles guides the model's self-improvement without manual labeling of which outputs are harmful. In the supervised learning phase, the model generates self-critiques and revised responses, which are then used for fine-tuning; in the reinforcement learning phase, the model compares responses to train a preference model, whose reward signal drives RLAIF. The authors report that the resulting assistant can explain its objections to harmful requests rather than simply refusing, and that the reasoning approach also improves human-evaluated performance and transparency.

## Practical use

It offers a two-stage workflow for reducing human labeling needs in harmlessness training and shows how explicit principles can be converted into revision data and preference feedback.

## Evidence and limitations

Only a summary was available, with no quantitative results or complete failure cases. Avoiding human harmlessness labels does not mean zero human oversight, and the reported results do not guarantee universal harmlessness.

[Source](https://www.anthropic.com/research/constitutional-ai-harmlessness-from-ai-feedback)
