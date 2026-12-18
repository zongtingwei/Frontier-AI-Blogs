---
article_id: 55cf833bc7db90864269
source_content_hash: 885c6ed28449ced53bc5fea12f7459ae27857761303ab62be1146573fe94f0bd
source_summary_hash: 62658bbb6afc7ed5be77402c4ffa2f6ce5a8e929182e2826c204d095324a845d
generated_at: '2026-12-18T01:59:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: predicts the parallelizability of neural network training on a wide
  range of tasks
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:32+00:00'
  input_hash: 9bedf1f8f137fafc2e75cecabdd4f414ddb6b47fb55969d1303b3791e63e9245
---

# How AI training scales

OpenAI's gradient noise scale is a statistical metric that predicts the maximum useful batch size in neural network training. Experiments on image recognition, language modeling, Atari games, and Dota validated the prediction, showing the noise scale typically grows by an order of magnitude during training, and harder tasks and stronger models tolerate larger batch sizes.

## Practical use

Helps practitioners estimate the effective batch size ceiling for data parallelism before training begins, avoiding wasted compute from excessive parallelism and informing trade-offs between training time and total compute cost; it can also inform speculation about the parallelizability of future larger models.

## Evidence and limitations

Conclusions rest on the tasks tested at the time of writing, with some evidence (e.g., stronger models showing higher noise scale on the same datasets) marked as preliminary. Predictions are approximations, not exact, and extrapolations to the future are the authors' speculation, not guarantees about specific systems.

[Source](https://openai.com/index/how-ai-training-scales)
