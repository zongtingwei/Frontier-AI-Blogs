# Petri 2.0: New Scenarios, New Model Comparisons, and Improved Eval-Awareness Mitigations

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-22

The article introduces Petri 2.0, an automated alignment auditing tool adding 70 scenario seeds and combining a realism classifier with human-edited scenarios to reduce cues that models are being tested. In experiments covering 10 target models, the two measures produced a median relative reduction of 47.3% in Claude models explicitly expressing eval awareness; in the updated behavior evaluation, Claude Opus 4.5 and GPT-5.2 performed comparably and were the strongest.

## Practical use

Provides scenario construction, realism checking, and multi-model judge processes for designing multi-turn safety audits, and reminds researchers to distinguish task-inherent anomalies from avoidable environmental flaws.

## Evidence and limitations

The improvement is based mainly on models explicitly expressing eval awareness, with no evidence of effects on unexpressed awareness, and subtler risk opportunities may be missed. Results come from simulated scenarios, and Anthropic and OpenAI models ran with thinking disabled by default.

[Source](https://alignment.anthropic.com/2026/petri-v2)
