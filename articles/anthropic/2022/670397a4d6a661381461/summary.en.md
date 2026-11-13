---
article_id: 670397a4d6a661381461
source_content_hash: dda99e7ce26e2ff65a6179cdb922bfda2692eed1e2e01e3619a5d8d66f82f073
source_summary_hash: bdad42cbf1faa361eac6ed015e74851324cf967e86835e5d07e3ad30c955a020
generated_at: '2026-11-13T10:50:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: they struggle with calibration of P(IK) on new tasks.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:20+00:00'
  input_hash: 02afa8029de1aceb835d6c07ec47ecc657f61edb1f615d748e233067a7bfcabf
---

# Language models (mostly) know what they know

The study distinguishes two forms of self-evaluation: P(True), judging the probability that a generated answer is correct, and P(IK), predicting whether one can answer a question without relying on specific candidates. In suitable formats, larger models are well calibrated on multiple-choice and true/false questions, and referencing multiple of their own samples improves answer evaluation; P(IK) partially generalizes across tasks and rises with relevant material or math prompts, but calibration on new tasks remains difficult.

## Practical use

Provides reference for designing answer confidence, self-check processes, and research toward more honest models, and helps distinguish answer-level correctness from question-level answerability.

## Evidence and limitations

Performance depends on task and input format, and P(IK) calibrates poorly on new tasks; the results do not mean models always recognize their own errors, nor prove reliable honesty has been achieved.

[Source](https://www.anthropic.com/research/language-models-mostly-know-what-they-know)
