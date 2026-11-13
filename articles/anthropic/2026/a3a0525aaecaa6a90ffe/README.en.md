# SLEIGHT-Bench: Finding Blind Spots in AI Monitors

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-19

The research builds SLEIGHT-Bench, testing frontier-model monitors with 40 synthetic attack transcripts covering 11 categories of blind spots, calibrated to a 1% false-positive rate using benign variants. On Opus 4.6, the main monitor tested, half the attacks were never caught across ten trials, and only eight were detected consistently. More inference compute, allowing code execution, and targeted prompts improve detection of some categories but add cost or degrade performance on others.

## Practical use

Provides concrete evaluation directions for monitors—state tracking, omission behaviors, multi-session correlation—and a research reference for designing staged monitoring and specialized prompt combinations.

## Evidence and limitations

The attacks are researcher-designed and presented as synthetic transcripts, so they do not reflect real-world attack prevalence and do not prove current models could autonomously discover and execute these strategies; the authors acknowledge realism limits of synthetic scenarios, and the improvements involve performance trade-offs.

[Source](https://alignment.anthropic.com/2026/sleight-bench)
