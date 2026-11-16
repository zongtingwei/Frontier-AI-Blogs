---
article_id: 6b32cdaa94e7096433b2
source_content_hash: ebe9cdd4d30d847838d81f7911fa210a39e445f859e70762a65628b6a7fc4ff7
source_summary_hash: 3ee06c203cbd120a47fb1498015113491e9733bfa59e8ee56bef411c821b009c
generated_at: '2026-11-16T13:03:29+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: By training the system to be an anomaly detector we could employ unsupervised
  learning
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:03:29+00:00'
  input_hash: 23729c361e80f27f5c400f7f00144d457785a282c9c155f368b38f7a09481bd0
---

# Kewpie Uses TensorFlow to Detect Defective Food Ingredients

Kewpie describes using TensorFlow for food-ingredient quality inspection, beginning with diced potatoes used in baby food and feeding more than 18,000 production-line photographs into the system. The team framed the task as unsupervised anomaly detection: the model learned acceptable ingredients and flagged mismatches. In a prototype test at the Tosu Plant, the system reportedly identified defective ingredients with near-perfect accuracy, while trained staff continued to review the output.

## Practical use

The case provides a reference for anomaly detection based on normal samples when defective examples are scarce, ingredient varieties are numerous, and inspection must run at conveyor-belt speed, with human review retained for quality control.

## Evidence and limitations

“Near-perfect accuracy” is Kewpie’s account of an early prototype; the post gives no dataset split, false-positive or false-negative rates, baseline comparison, or independent validation. The example focused mainly on diced potatoes and cannot be generalized to other ingredients or plants.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/how-ai-can-help-make-safer-baby-food-and-other-products)
