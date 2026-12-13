# Making Claude a better electrical engineer

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-12

Anthropic partnered with circuit board maker Diode Computers to have Claude automatically generate PCB reference designs from chip documentation, using Diode's Starlark-based domain-specific language Zener. Training improvements targeted common failure modes such as omitting datasheet configuration details, misreading reference schematics, and misusing Zener. Evaluation used a custom testbench that scores high-level requirements, and in blind comparisons Diode's electrical engineers preferred Claude Sonnet 4.5's reference designs 8 out of 10 times.

## Practical use

Shows how explicit success criteria and expert-scored testbenches can define and improve model performance on domain-specific agentic tasks, and provides a template for how enterprises can partner with Anthropic to improve Claude; also useful for engineers using Claude Code to generate hardware design documentation.

## Evidence and limitations

Evaluation samples came from Diode's test set and preference judgments were made by Diode engineers, making this a company-reported result without disclosed sample size or statistical details. Improvements are reflected in Sonnet 4.5 and later models, and conclusions are limited to this reference design task, not other electrical engineering tasks.

[Source](https://claude.com/resources/articles/making-claude-a-better-electrical-engineer)
