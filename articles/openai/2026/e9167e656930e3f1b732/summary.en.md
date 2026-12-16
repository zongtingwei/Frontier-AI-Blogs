---
article_id: e9167e656930e3f1b732
source_content_hash: 98113bfb1eb4b69a2a4e0b63146fe49cd8d4d5b25da03ed9384e3ca6152da512
source_summary_hash: b73b05383e135975d52abf03df9859fd56674831486bb592f7fae459823a9262
generated_at: '2026-12-16T03:47:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we estimate that ~30% of SWE-bench Pro tasks are broken
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:48:12+00:00'
  input_hash: 77fd23549fb9c0091ee3cb0449c1eeac078a032b241a892c4515eb330d8ee8d7
---

# Separating signal from noise in coding evaluations

OpenAI audited the public 731-task set of the coding benchmark SWE-Bench Pro, using an automated pipeline to flag 286 suspected-defective tasks and then having a Codex-based investigation agent review them, supplemented by human annotation from 5 senior engineers. The agent pipeline flagged 200 tasks (27.4%) as broken, while human annotation identified 249 (34.1%); OpenAI estimates about 30% of tasks are problematic. The main defect categories are overly strict tests, underspecified prompts, low-coverage tests, and misleading prompts, and OpenAI retracted its earlier recommendation to switch to SWE-Bench Pro.

## Practical use

Provides grounds for questioning model pass rates on SWE-Bench Pro and demonstrates a reusable agent-assisted audit workflow for checking benchmark data quality at scale, useful for benchmark designers for its problem taxonomy and methodology.

## Evidence and limitations

The audit covered the public 731-task set, with detailed checks focused on the subset flagged by the initial screening rather than a full item-by-item human review; it is a blog assessment of the dataset at that time. The agent and human annotations disagreed on category assignment (74% overlap), and conclusions cannot be extrapolated to other benchmarks or other points in time.

[Source](https://openai.com/index/separating-signal-from-noise-coding-evaluations)
