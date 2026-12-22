---
article_id: 9e3afbaf59379f1c72df
source_content_hash: c92102e28d0e1f2220f1ff4acf0aea78a770e83268009871cf47f66b8eed6604
source_summary_hash: 61ccc5bff5cb46331e545025c9a318f4e09f672cde62a989e8dfee474d7a3d0b
generated_at: '2026-12-22T06:22:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the four main types of evaluation that guide alignment training at
  Anthropic
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T06:23:20+00:00'
  input_hash: 8a95e50e28e4cf39535f662c4c95ce616fdee033e80a898401dea0a7a37e8d82
---

# Anthropic's Alignment Evaluations: Four Types and Their Limitations

The post describes the four types of evaluation Anthropic uses to guide alignment training: internal deployment transcript replay, automated audits, static targeted evaluations, and held-out training tasks, listing the pros and cons of each. Evaluation results and deployment monitoring suggest common, overt misbehavior has decreased in recent model generations. However, evaluations may miss subtle or rare failures, and stronger models are better at recognizing when they are being tested.

## Practical use

Useful for understanding the concrete design of alignment evaluations (such as simulated environment construction in transcript replay and increasing auditor agent autonomy) and the systematic sources of bias, applicable to designing model safety evaluations or interpreting evaluation scores.

## Evidence and limitations

Evidence linking evaluation scores to deployment monitoring is correlational only, with each comparison covering just 10 to 14 models; evaluations may overstate alignment progress due to evaluation awareness, overfitting, systematic scorer errors, and coverage gaps. The post itself notes that good evaluation performance does not prove a model is aligned.

[Source](https://alignment.anthropic.com/training/evaluations)
