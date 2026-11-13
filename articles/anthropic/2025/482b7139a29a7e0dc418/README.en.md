# Building AI for cyber defenders

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-29

Anthropic describes training work for vulnerability discovery, patching, and simulated infrastructure testing, reporting Sonnet 4.5 matches or exceeds Opus 4.1 on several cybersecurity benchmarks. In official testing, Cybench pass rate was 76.5% with ten attempts per task; CyberGym scored 28.9% under a $2 per-vulnerability budget, rising to reproducing bugs in 66.7% of programs with relaxed constraints and thirty attempts. The post also covers preliminary patch research and partner feedback, urging defenders to build evaluations that reflect real workloads.

## Practical use

Helps security teams understand how attempt counts and cost budgets affect benchmark results, and to design separate evaluations for vulnerability discovery, patch validation, and actual defensive work.

## Evidence and limitations

Benchmarks and simulated tasks do not represent complex production environments. In the patch research, 15% of semantic-equivalence judgments came from model self-assessment against human patches, possibly missing other valid fixes, and partner benefits are self-reported cases.

[Source](https://www.anthropic.com/research/building-ai-cyber-defenders)
