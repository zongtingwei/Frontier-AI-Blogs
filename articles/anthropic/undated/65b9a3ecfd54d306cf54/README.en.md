# Gambit Robotics Builds a Real-Time Sous-Chef Device with Claude

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Gambit Robotics (founded January 2025) built a kitchen assistant device on Claude that combines an RGB camera, thermal imaging camera, and voice to parse recipes from any source in real time and guide cooking step by step based on the user's actual progress. The company reports recipe parse success rates above ~97%, Claude Code writing roughly 90% of the code, and a working prototype within days of integrating Claude. It chose Claude for its reasoning ability, long context, natural tone, and adherence to 10–15% more prompt rules than other models they tested.

## Practical use

Shows how to apply a multimodal model to a real-time physical setting: recipe parsing, visual and thermal monitoring, dynamically adjusting step plans, and using Claude Code's multi-context windows and Plan mode to speed up development of stateful, complex logic.

## Evidence and limitations

The figures come from Gambit's self-reported results in an Anthropic customer case study; the success rate and code proportion are not independently verified. Feedback is based on ~six months of testing across multiple prototypes, as stated by the company rather than a third-party evaluation.

[Source](https://claude.com/customers/gambit)
