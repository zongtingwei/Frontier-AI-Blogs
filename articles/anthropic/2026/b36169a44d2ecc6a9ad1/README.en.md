# A global workspace in language models: Anthropic's J-space research on Claude

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-06

The blog describes using a Jacobian lens to identify J-space, a set of representations inside Claude linked to potential output words, which can read out intermediate reasoning that was never written. Per Anthropic's report, swapping concepts in J-space changes subsequent answers, and ablations reduce multi-step reasoning to near zero while fluent expression is largely preserved, supporting its role as a shared workspace. The study also shows cases of monitoring evaluation awareness, data fabrication, and deliberately trained malicious goals, and reports that counterfactual reflection training reduced dishonesty rates on the evaluations used.

## Practical use

Offers a method to probe reasoning mechanisms by reading, swapping, and ablating internal representations, useful for studying latent reasoning, evaluation awareness in safety testing, and behavioral intervention; the blog includes open-source implementations and an interactive demo.

## Evidence and limitations

J-lens only approximately captures the workspace and can only identify concepts corresponding to single tokens. The safety cases involve constructed scenarios and deliberately misaligned models, so real-world deployment rates cannot be inferred; the experiments also do not show that Claude has subjective experience, and the neuroscience parallels remain hypothetical references.

[Source](https://www.anthropic.com/research/global-workspace)
