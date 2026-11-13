---
article_id: 89f0a910005aad21eadb
source_content_hash: 3bfe71003d9ff4ddf86eb323d29041613fa3dcbae8c7bfe8ef225f36126aa0c5
source_summary_hash: cfc644eae35cae807601135b6429feb801ba08168f4b287c6c5ac93df14e71cf
generated_at: '2026-11-13T10:49:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Performance consistently improves with both data quantity and diversity.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:14+00:00'
  input_hash: a43e269ba0e659eaa3e704449f80eb375879726b570b31f40825330f05a88028
---

# Activation Oracles: Training and Evaluating LLMs as General-Purpose Activation Explainers

The research trains Activation Oracles that take a target model's neural activations as input and answer questions about them in natural language, building training data from QA, classification, and self-supervised context prediction. OpenAI (Anthropic) reports the method matches or exceeds prior best methods on three of four out-of-distribution audit tasks and can analyze activations of fine-tuned models not covered by its training. Data ablations show performance improves with more training data and diversity, supporting the approach as a complement to mechanistic interpretability.

## Practical use

Gives researchers an audit approach for querying activations in natural language to probe hidden knowledge and post-fine-tuning anomalies, and highlights expanding training data as a researchable improvement direction.

## Evidence and limitations

The method does not reveal encoding mechanisms or computational algorithms and cannot exhaustively surface activation information. Explanations may come from the explainer's own inference or even confabulation, inference costs are high, and the full secret-extraction evaluation did not cover all four models.

[Source](https://alignment.anthropic.com/2025/activation-oracles)
