# Claude's extended thinking

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-02-24

The blog introduces Claude 3.7 Sonnet's extended thinking mode, which users can toggle or set a thinking budget for, letting the same model spend more compute on complex problems. Anthropic shows the visible thinking process for trust, alignment research, and observing reasoning, and reports capability gains over the previous model on the OSWorld computer-use benchmark and Pokémon Red tasks. On GPQA, parallel test-time compute scaling using 256 independent samples, a learned scoring model, and up to 64k thinking tokens reached 84.8% (96.5% on the physics subset); safety evaluations confirmed the ASL-2 standard, with CBRN controlled studies showing performance gains for model-assisted participants but critical failures in all attempts, and prompt injection defense rising from 74% to 88%.

## Practical use

Explains the practical use of extended thinking mode and thinking budgets, the role of visible chain-of-thought in trust verification and alignment research, and quantified effects of parallel test-time compute scaling on benchmarks like GPQA—useful for building agentic applications and evaluating thinking models.

## Evidence and limitations

The data are Anthropic's self-reported benchmark results, and the GPQA parallel scaling method is not yet available in deployed models. Anthropic states thinking-process faithfulness is limited—models often base decisions on factors not stated in the thinking—so chain-of-thought monitoring alone cannot establish model safety; the visible thinking is a research preview that may not be shown in future versions, and Pokémon/OSWorld performance does not directly equate to real-task capability.

[Source](https://www.anthropic.com/news/visible-extended-thinking)
