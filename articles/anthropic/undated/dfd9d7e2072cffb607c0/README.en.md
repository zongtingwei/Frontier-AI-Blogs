# How Shortcut uses Opus 4.6 to tackle complex spreadsheet work for enterprises

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Shortcut, a spreadsheet tool by Fundamental Research Labs, uses Claude for data extraction, formula generation, error detection, and model auditing. Enterprises reported that switching to Opus 4.6 without changing prompts raised their internal benchmark score on real Excel tasks from 7.29 to 8.08 out of 10. Complex workbooks are handled by multiple sub-agents checking different sheets in parallel, with a main agent consolidating findings, making a plan, and handing approved changes to new agents for execution.

## Practical use

Provides a concrete workflow reference for cross-sheet analysis: gather context from sheets in parallel, plan centrally and clarify requirements, then implement changes in independent execution contexts; also demonstrates evaluating model upgrades with verifiable answers.

## Evidence and limitations

Scores come from an enterprise internal benchmark without disclosed question counts, scoring rubrics, or statistical uncertainty; daily hours saved are self-reported experience. The unchanged-prompt upgrade result does not guarantee generalization to other workbooks or enterprise workflows.

[Source](https://claude.com/customers/shortcut)
