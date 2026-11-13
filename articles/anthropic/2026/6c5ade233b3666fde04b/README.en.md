# Evaluating Claude's bioinformatics research capabilities with BioMysteryBench

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-29

The article introduces BioMysteryBench, built from real biological data with 99 tasks having verifiable answers, allowing models to install tools and access specified databases, and scored on final answers rather than analysis paths. The benchmark includes 76 tasks solved by at least one expert and 23 hard tasks unsolved by an expert panel; Anthropic reports Claude Mythos Preview achieved a 30% solve rate on the latter. Analysis notes the model combines existing knowledge with cross-validation across multiple methods, but prior knowledge can also cause misjudgments.

## Practical use

Offers a reference for evaluating bioinformatics agents: use answers confirmed by objective metadata or experiments, require verification notebooks, and allow different analysis methods to reach the same conclusion.

## Evidence and limitations

This is a computational-task benchmark; experiments or clinical findings serve to determine answers, not to show the model conducted new wet-lab or clinical validation. The expert panel's failure to solve tasks does not mean no human can, and a verification notebook does not guarantee the task can be solved from scratch.

[Source](https://www.anthropic.com/research/Evaluating-Claude-For-Bioinformatics-With-BioMysteryBench)
