---
article_id: 0c2202271521231ffbab
source_content_hash: 99f20b4b567bd7981a99ec816809dbfed8b2e95efb67fc1b8c398f758e43776a
source_summary_hash: 274f7370025cd554967558b2bc64c23a6fd0bfaecdf787890ee26110c246fdf5
generated_at: '2026-11-13T15:45:27+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Across all conditions, longer reasoning and action sequences increase
  error-incoherence.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 2cfed3b499dbdcbaaf5467037f9f59b36ab112742bee856d047cc8ac49d9db7d
---

# Inconsistent AI Failures: Model Scale, Task Complexity, and Bias–Variance Decomposition

The report decomposes a fixed model's errors under input-context and output-sampling randomness into squared bias and variance, defining error incoherence as variance's share of total error, and evaluates GPQA, MMLU, SWE-Bench Verified, safety self-report questions, and synthetic optimization tasks, generally sampling each question at least 30 times and measuring outputs through answer probabilities, unit-test pass vectors, or open-response text embeddings. Naturally occurring longer reasoning or action sequences generally correlate with greater incoherence, including when responses to the same question are split at their median length; scaling Qwen3 improves overall performance and reduces incoherence on easy questions but produces a noisy upward trend on the hardest questions, while simulated quadratic-function optimization shows bias declining faster than variance in larger models, allowing lower total error alongside a higher variance share. Interventions that increase reasoning budgets improve accuracy but slightly reduce incoherence in only some models, while averaging answer probabilities across multiple o4-mini responses on GPQA reduces Brier variance approximately inversely with ensemble size, with bias largely unchanged; these findings support evaluating systematic errors separately from random failures but do not establish that longer reasoning causes incoherence or rule out risks from misspecified objectives.

## Practical use

The study offers diagnostics beyond accuracy for long-horizon agent evaluation: repeat the same task, record bias, variance, and variance's share of error separately, and compare them across task difficulty, action length, and reasoning budget. This can inform research on ensemble and error-correction strategies.

## Evidence and limitations

Reasoning length is only a proxy for complexity, the mechanisms behind increasing incoherence remain unverified, and scaling effects depend on models, tasks, and metrics, with exceptions for Llama3 on MMLU; safety questions measure self-reports, open-response analysis measures only embedding variance, neither directly identifies actual objectives or dangerous behavior, and the stability of 30-sample estimates mainly concerns aggregate results. Synthetic optimization and small subjective surveys cannot be directly extrapolated to real-world risk, while irreversible actions in real environments constrain the applicability of ensembles.

[Source](https://arxiv.org/pdf/2601.23045)
