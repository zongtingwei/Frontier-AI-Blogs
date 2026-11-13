---
article_id: dcb04574301fb527601c
source_content_hash: 0b4ef7745957371dedf3a6930dd212398775b84085f5e759f6b755d64d94f176
source_summary_hash: 5517c8b2a95090c1bff83cc45b6ec9ee41d165d1472196c3c86f779c4ae3c814
generated_at: '2026-11-13T10:50:51+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: In our experiments, RBR-trained models demonstrated safety performance
  comparable to those trained with human feedback.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:04+00:00'
  input_hash: 2d297b218185325746bc75c78aff7b8ef38990d8004b1c9e79e9af1c67e4b887
---

# Improving Model Safety Behavior with Rule-Based Rewards

The article introduces Rule-Based Rewards (RBR): desired behaviors are decomposed into scoreable propositions, a fixed language model scores them, a linear reward is fitted from few examples, and it is combined with helpfulness rewards in reinforcement learning. Official experiments report safety performance comparable to human-feedback training, fewer false refusals of safe requests, and no degradation on common capability benchmarks. The article notes rules are easy to update with policy but subjective quality judgments may still need human feedback.

## Practical use

A methodological reference for turning explicit safety specifications into training signals while evaluating the trade-off between safe refusals and normal responses.

## Evidence and limitations

Results come from the paper's experiments and do not guarantee safety in all settings. The scoring model can transmit biases, subjective tasks are hard to rule-ify, and the authors planned broader ablations and human evaluations.

[Source](https://openai.com/index/improving-model-safety-behavior-with-rule-based-rewards)
