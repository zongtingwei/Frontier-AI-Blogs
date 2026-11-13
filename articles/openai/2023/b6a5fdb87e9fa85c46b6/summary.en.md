---
article_id: b6a5fdb87e9fa85c46b6
source_content_hash: d380e049adcc17e6d29e03b142a90fc3cc9f2e2f8567bc1eb2e7282f4f98550c
source_summary_hash: 8a8b06eae84e65bba43ba377491a70e2eae850425d1a24b193e0bfb94a3f34f9
generated_at: '2026-11-13T10:56:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We generate many solutions for each problem and then pick the solution
  ranked the highest
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:10+00:00'
  input_hash: cbdba6749c3e8cd30627bce2ae09945edd633e3d1384805241bab95e7910cc28
---

# Improving mathematical reasoning with process supervision

The study compares process supervision, which evaluates each reasoning step, with outcome supervision, which evaluates only final results, using reward models tested on the MATH dataset. Multiple candidate solutions are generated per problem and the reward model picks the highest-ranked answer; the reported final-answer accuracy is higher with process supervision, and the advantage grows as more candidates are generated. The process supervision data is released, and the authors argue step-level feedback encourages reasoning that humans endorse and can inspect more easily.

## Practical use

Useful as a reference for filtering math solutions and training reward models, especially for comparing the benefits of step-level versus final-answer labeling.

## Evidence and limitations

The conclusions come from math tasks and multi-candidate selection, so they do not directly extend to single-generation performance or cross-domain gains; human-endorsed reasoning also does not prove the model is fully aligned.

[Source](https://openai.com/index/improving-mathematical-reasoning-with-process-supervision)
