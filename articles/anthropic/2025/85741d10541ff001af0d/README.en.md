# Building and evaluating alignment auditing agents

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-07-24

The research builds three types of agents—investigation, behavioral evaluation, and breadth-first red-teaming—and tests them on models with deliberately planted alignment issues. In a more realistic open-ended investigation setting, the investigation agent succeeded 13% of the time, rising to 42% when aggregating multiple investigations and continuing verification; the evaluation agent correctly distinguished models with specified behaviors from baselines in 88% of runs, and breadth-first red-teaming found seven of ten planted behaviors. The tools were also applied to audits of real models but still require human review and guidance.

## Practical use

Provides reusable task decomposition, known-defect test environments, and tool-ablation ideas for automated safety auditing, revealing the roles of semantic search, interpretability tools, and aggregating multiple investigations.

## Evidence and limitations

Main quantitative results come from artificially planted issues, and some environments served for both development and testing. Agents tend to fixate on early hypotheses, miss subtle behaviors, and lose investigation state, so success rates should not be read as coverage of real-world risk.

[Source](https://alignment.anthropic.com/2025/automated-auditing)
