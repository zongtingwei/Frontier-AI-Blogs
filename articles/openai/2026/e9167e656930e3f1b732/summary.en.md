---
article_id: e9167e656930e3f1b732
source_content_hash: 7c7724cc1313d9edfb8e544612ac0f13987102c956cc8e753b77064b43834071
source_summary_hash: 4c9b7b6f22570938b61023b57d099dec92c0958e8e29d29b927b7d1a3a3cc83b
generated_at: '2026-11-13T10:55:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our datapoint analysis pipeline flagged 200 (27.4%) broken tasks
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:11+00:00'
  input_hash: c65aed136cbb903fc0da46f6fba3e269b2e9e6f8f51abba8b4b18998b1a9b88b
---

# Separating signal from noise in coding evaluations

OpenAI audited the 731 public tasks in SWE-Bench Pro, automatically flagging 286 suspected problem tasks, then ran agent-assisted investigations and review of each flagged task by five engineers. The two review tracks respectively identified 200 and 249 tasks with issues undermining evaluation validity, including overly strict tests, missing requirements, insufficient coverage, and misleading prompts. Based on this, OpenAI estimates roughly 30% of tasks are problematic, retracts its earlier recommendation to use the benchmark, and calls for stronger task design and quality checks focused on model capabilities.

## Practical use

Provides a concrete audit process and problem taxonomy for coding benchmarks, helping distinguish genuine model failures from test misjudgments and cases where incomplete implementations still pass tests.

## Evidence and limitations

The deep review focused on the automatically flagged subset, so other problems may have been missed, and human and agent judgments diverged. The ~30% figure is an estimate from this audit and should not be used directly to adjust all model scores.

[Source](https://openai.com/index/separating-signal-from-noise-coding-evaluations)
