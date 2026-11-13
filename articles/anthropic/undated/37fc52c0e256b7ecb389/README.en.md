# Circuits Updates - August 2025

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Using a single attribution graph on Claude Haiku 3.5, the article examines how role prompting changes answers: when asked to role-play as a preschooler, the model says it doesn't know the square root of 27, whereas the default persona answers correctly. The authors propose a local circuit from the child concept to role-play to 'I don't know' and observe behavior changes via feature interventions; difficulty-related features also participate, and the model still answers the square root of 25 under the same role.

## Practical use

Offers a case study on how role prompting relates to knowledge expression, showing how to combine attribution graphs with activation interventions to distinguish between what the model knows and whether it reports an answer under a role setting.

## Evidence and limitations

This is a preliminary case on a single model with a few prompts; some interventions required large magnitudes, suggesting the circuit explanation is incomplete. It does not show that expert roles improve answer quality or establish a mechanism applicable to all roles.

[Source](https://transformer-circuits.pub/2025/august-update/index.html)
