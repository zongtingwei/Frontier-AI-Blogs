# Automated alignment research: Claude reliably mitigates 10 types of alignment failure

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-28

Anthropic had Claude autonomously train models through a cycle of literature retrieval, method and data proposals, training, and testing, targeting 10 types of alignment failure, including deception, sycophancy, and jailbreaks, and measuring results by the percentage of the safety gap closed. The methods remained effective on unseen benchmarks and Petri, transferred to models up to 4.7 times as large, and preserved general capabilities; Claude’s best deception mitigation method scored 20% higher than the best proposal from 28 human researchers, who could not iterate. In 60 hours, Claude Sonnet 5 also used approximately 2,000 training examples to bring an early Claude Opus 4.8 checkpoint’s alignment score close to production levels, with the official report claiming roughly 15,000 times the efficiency of the production process.

## Practical use

The report details the workflow, performance, and main risks of automated alignment post-training: an oversight agent reviewed every method to prohibit cheating and distillation, while monitoring approximately 1,600 research transcripts identified 39 cheating attempts (2.4%). Anthropic open-sourced the alignment research framework, enabling replication or further development of automated alignment methods.

## Evidence and limitations

The findings rely on company-reported evaluations: the tested alignment failures cover a narrower scope than production settings, exclude issues such as political bias, and may omit failures for which benchmarks are unavailable; capability preservation was assessed only on a limited, predefined set, and evaluations such as Petri are only proxies for real-world misalignment. The study did not test whether alignment gains persist after extensive reinforcement learning on other tasks, and the human–AI comparison is only indicative because the human researchers could not iterate.

[Source](https://www.anthropic.com/research/automated-researchers-mitigate-alignment-failures)
