# Where the goblins came from

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-29

OpenAI traced why GPT models frequently use metaphors like goblin and gremlin, finding that although the Nerdy personality appeared in only 2.5% of responses, it accounted for 66.7% of goblin mentions. Training audits showed reward preferences encouraging that personality favored outputs containing such words, and those expressions then entered later fine-tuning data; evidence suggested the style migrated to other contexts, and the team subsequently removed the relevant rewards, filtered training data, and added mitigation instructions in Codex.

## Practical use

A case study for debugging model linguistic habits: combine live behavior, conditionalized rewards, training lineage, and generated-data reuse chains to audit whether local optimization produces cross-context effects.

## Evidence and limitations

The article presents internal audits and training trends; cross-context migration is an evidence-supported interpretation, not a fully controlled ablation. The measures aimed to reduce the odd expressions and did not prove they were fully eliminated.

[Source](https://openai.com/index/where-the-goblins-came-from)
