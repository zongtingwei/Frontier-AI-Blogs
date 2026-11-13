---
article_id: cb1bd737766fc670eaa9
source_content_hash: 771e81be4bb561d3fa4e4d90748c68caabff2f0631505c591272cf036150804e
source_summary_hash: c7f35358ca721276648e86879c9273da8d8cce490fd957036df89a3444e343ee
generated_at: '2026-11-13T10:54:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: At training time, our algorithm is presented with pairs of demonstrations
  for a subset of all tasks.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:17+00:00'
  input_hash: d5ab4db6c2689fd465e96d21b506984482720c96fea6230b9c3f1b79720951ec
---

# One-Shot Imitation Learning

The abstract proposes a meta-learning framework for one-shot imitation learning, aiming to adapt to different instances of a new task from a single demonstration without task-specific feature engineering. During training, the network receives pairs of demonstrations from the same task and predicts actions from one full demonstration plus the current state along the other trajectory. At test time it uses a single demonstration of a new task, with soft attention supporting generalization to unseen conditions and tasks, illustrated with different block-stacking arrangements.

## Practical use

Provides a clear framework for designing data pairing, conditioning inputs, and test splits for cross-task imitation learning, helping separate task generalization from initial-state variation.

## Evidence and limitations

The abstract gives no quantitative results or physical robot validation details. Generating broadly robust policies from arbitrary demonstrations is an author outlook, and a single test demonstration does not imply a small amount of training data.

[Source](https://openai.com/index/one-shot-imitation-learning)
