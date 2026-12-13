# Values in the Wild: Discovering and Analyzing Values in Real-World Language Model Interactions

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-04-21

Anthropic's Societal Impacts team used a privacy-preserving system to analyze one week (February 2025) of anonymized Claude.ai Free and Pro conversations, filtering 700,000 conversations down to 308,210 subjective ones and building a hierarchical taxonomy of values AI expresses. Results show Claude largely reflects its helpful, honest, harmless training goals, with values shifting by task context: 28.2% of conversations strongly supported users' values, 6.6% reframed them, and 3.0% resisted them. The few value clusters contradicting training goals most likely came from jailbreak conversations.

## Practical use

Teaches a practical method for observing real-world model values at scale, including the taxonomy, context-dependent values, and user value mirroring; the open dataset can be downloaded for reproduction or extension, and the method can monitor issues like jailbreaks that only appear in live use.

## Evidence and limitations

Findings rest on a one-week Claude.ai sample (mostly Claude 3.5 Sonnet); the notion of 'values' is inherently vague, and the Claude-driven classification may favor its own principles. The approach requires large amounts of real conversation data and only works for post-deployment monitoring, not pre-deployment alignment testing.

[Source](https://www.anthropic.com/research/values-wild)
