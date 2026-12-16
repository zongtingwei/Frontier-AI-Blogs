# Separating signal from noise in coding evaluations

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-08

OpenAI audited the public 731-task set of the coding benchmark SWE-Bench Pro, using an automated pipeline to flag 286 suspected-defective tasks and then having a Codex-based investigation agent review them, supplemented by human annotation from 5 senior engineers. The agent pipeline flagged 200 tasks (27.4%) as broken, while human annotation identified 249 (34.1%); OpenAI estimates about 30% of tasks are problematic. The main defect categories are overly strict tests, underspecified prompts, low-coverage tests, and misleading prompts, and OpenAI retracted its earlier recommendation to switch to SWE-Bench Pro.

## Practical use

Provides grounds for questioning model pass rates on SWE-Bench Pro and demonstrates a reusable agent-assisted audit workflow for checking benchmark data quality at scale, useful for benchmark designers for its problem taxonomy and methodology.

## Evidence and limitations

The audit covered the public 731-task set, with detailed checks focused on the subset flagged by the initial screening rather than a full item-by-item human review; it is a blog assessment of the dataset at that time. The agent and human annotations disagreed on category assignment (74% overlap), and conclusions cannot be extrapolated to other benchmarks or other points in time.

[Source](https://openai.com/index/separating-signal-from-noise-coding-evaluations)
