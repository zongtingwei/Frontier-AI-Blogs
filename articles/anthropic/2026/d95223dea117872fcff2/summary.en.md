---
article_id: d95223dea117872fcff2
source_content_hash: b651568a12bea11d9b0128e1dedf17d600d269f8f1facb0fe574bbf452788509
source_summary_hash: 31686b4f7dca1a5e013deecef10b41f10597ead11f3ea4820ee1527b2de926d1
generated_at: '2026-11-13T10:46:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: None of the three tools beats the transcript-only baseline (Figure
  4).
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:11+00:00'
  input_hash: 492b46b904933bac1ed91040950da2ca08936b1158a95a37270d3c42d30bb113
---

# Would This Change Your Answer? Evaluating Explanations of LLM Behavior in the Wild with Counterfactual Experiments

The research proposes the CHIVE agent pipeline, which discovers anomalous behaviors in model conversations, measures behavior changes by modifying prompts and resampling, and produces counterfactual evaluation and training data. In experiments, prediction agents equipped with activation oracle, natural language autoencoder, or sparse autoencoder tools did not beat a baseline that read only the conversation transcript. The team also used this data to train Qwen3-8B and Qwen3.5-397B-A17B to predict the effects of prompt modifications, observing improvements on held-out prompt-hint tasks and other held-out scenarios.

## Practical use

Provides an actionable reference for testing model behavior explanations: evaluate explanations against measured post-intervention outcomes, set a transcript-only baseline, and distinguish newly added evidence from tools versus information already in the transcript.

## Evidence and limitations

Open-ended explanations are model-generated and not treated as ground truth; evaluations mostly involve simpler behaviors and differ from the complex internal-state investigations in system cards. The null result only constrains the tested tools and settings and does not prove all interpretability methods useless, and tool readings remain only suggestive evidence for causal claims.

[Source](https://alignment.anthropic.com/2026/chive)
