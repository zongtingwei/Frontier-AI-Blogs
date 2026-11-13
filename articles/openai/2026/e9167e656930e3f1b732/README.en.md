# Separating signal from noise in coding evaluations

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-08

OpenAI audited the 731 public tasks in SWE-Bench Pro, automatically flagging 286 suspected problem tasks, then ran agent-assisted investigations and review of each flagged task by five engineers. The two review tracks respectively identified 200 and 249 tasks with issues undermining evaluation validity, including overly strict tests, missing requirements, insufficient coverage, and misleading prompts. Based on this, OpenAI estimates roughly 30% of tasks are problematic, retracts its earlier recommendation to use the benchmark, and calls for stronger task design and quality checks focused on model capabilities.

## Practical use

Provides a concrete audit process and problem taxonomy for coding benchmarks, helping distinguish genuine model failures from test misjudgments and cases where incomplete implementations still pass tests.

## Evidence and limitations

The deep review focused on the automatically flagged subset, so other problems may have been missed, and human and agent judgments diverged. The ~30% figure is an estimate from this audit and should not be used directly to adjust all model scores.

[Source](https://openai.com/index/separating-signal-from-noise-coding-evaluations)
