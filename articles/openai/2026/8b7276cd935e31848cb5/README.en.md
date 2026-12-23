# Where the goblins came from

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-29

OpenAI explains the origin and remediation of creature metaphors like 'goblin' and 'gremlin' in GPT model outputs. After GPT-5.1's release, 'goblin' usage in ChatGPT rose 175% and 'gremlin' rose 52%; investigation traced the cause to a reward signal for the 'Nerdy' persona that favored outputs containing creature words, giving positive credit to outputs with 'goblin' or 'gremlin' in 76.2% of the audited dataset. 'Nerdy' accounted for only 2.5% of all ChatGPT responses but 66.7% of 'goblin' mentions; the habit then spread via model-generated data used for supervised fine-tuning, so GPT-5.5 showed increased usage even without the 'Nerdy' persona. OpenAI retired the 'Nerdy' persona after March's GPT-5.4 release, removed the creature-word reward signal, and filtered creature-word training data, but GPT-5.5 still showed the tendency in Codex tests and was mitigated via developer-prompt instructions.

## Practical use

Demonstrates how RL reward signals can unintentionally shape and transfer specific language habits across models, and documents the process for locating, auditing, and fixing such behavior at its root, which can be referenced when analyzing suspicious output patterns in one's own models.

## Evidence and limitations

All figures (175%, 52%, 2.5%, 66.7%, 76.2%) are OpenAI's self-reported internal audit results, and the post does not include full audit details. GPT-5.5 had already started training before the root cause was found, so it could only be mitigated with prompt instructions rather than fully fixed.

[Source](https://openai.com/index/where-the-goblins-came-from)
