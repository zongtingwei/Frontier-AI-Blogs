# Inconsistent AI Failures: Model Scale, Task Complexity, and Bias–Variance Decomposition

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/d3f5ac3eaf880d8d75f70f27e1800f2021cba9875c4cddc41dbd7978fb42cd8f.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-04-10

The report decomposes a fixed model's errors under input-context and output-sampling randomness into squared bias and variance, defining error incoherence as variance's share of total error, and evaluates GPQA, MMLU, SWE-Bench Verified, safety self-report questions, and synthetic optimization tasks, generally sampling each question at least 30 times and measuring outputs through answer probabilities, unit-test pass vectors, or open-response text embeddings. Naturally occurring longer reasoning or action sequences generally correlate with greater incoherence, including when responses to the same question are split at their median length; scaling Qwen3 improves overall performance and reduces incoherence on easy questions but produces a noisy upward trend on the hardest questions, while simulated quadratic-function optimization shows bias declining faster than variance in larger models, allowing lower total error alongside a higher variance share. Interventions that increase reasoning budgets improve accuracy but slightly reduce incoherence in only some models, while averaging answer probabilities across multiple o4-mini responses on GPQA reduces Brier variance approximately inversely with ensemble size, with bias largely unchanged; these findings support evaluating systematic errors separately from random failures but do not establish that longer reasoning causes incoherence or rule out risks from misspecified objectives.

## Practical use

The study offers diagnostics beyond accuracy for long-horizon agent evaluation: repeat the same task, record bias, variance, and variance's share of error separately, and compare them across task difficulty, action length, and reasoning budget. This can inform research on ensemble and error-correction strategies.

## Evidence and limitations

Reasoning length is only a proxy for complexity, the mechanisms behind increasing incoherence remain unverified, and scaling effects depend on models, tasks, and metrics, with exceptions for Llama3 on MMLU; safety questions measure self-reports, open-response analysis measures only embedding variance, neither directly identifies actual objectives or dangerous behavior, and the stability of 30-sample estimates mainly concerns aggregate results. Synthetic optimization and small subjective surveys cannot be directly extrapolated to real-world risk, while irreversible actions in real environments constrain the applicability of ensembles.

[Source](https://arxiv.org/pdf/2601.23045)
