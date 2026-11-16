---
article_id: c7e351546c3499502b6f
source_content_hash: 51425160bbf372a7c0a58afe031a333d5d7ac9349cf227aa95167287eea55372
source_summary_hash: ee566e9b2b109303385dd08991e64fc1bfca1359b2dcd03df718c9cef8fcce5c
generated_at: '2026-11-16T12:47:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a model with 32 billion parameters that achieves performance comparable
  to DeepSeek-R1
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:04+00:00'
  input_hash: 1eee59b8aec54ef1a9b1e0ec82475fb0e9eb1ff9702e397fe940021ec97bf76d
---

# QwQ-32B: Embracing the Power of Reinforcement Learning

The blog introduces QwQ-32B, a 32B-parameter reasoning model claimed to achieve performance comparable to DeepSeek-R1, which has 671B parameters (37B activated). Training started from a cold-start checkpoint: stage one applied RL with outcome-based rewards (accuracy verifier for math and a code execution server for coding), and stage two used RL with a general reward model and rule-based verifiers to improve instruction following and agent performance. The model is benchmarked on math, coding, and general problem-solving against DeepSeek-R1-Distill models and o1-mini.

## Practical use

Useful for learning the two-stage RL training scheme (outcome-based rewards replacing traditional reward models) and how agent capabilities with environmental feedback were integrated into RL; includes Transformers and DashScope usage examples, with Apache 2.0 open weights.

## Evidence and limitations

Comparability with DeepSeek-R1 is based on self-reported benchmark charts without concrete numbers in the text; RL details are relatively brief, and training data and hyperparameters are not fully disclosed in the post.

[Source](https://qwenlm.github.io/blog/qwq-32b)
