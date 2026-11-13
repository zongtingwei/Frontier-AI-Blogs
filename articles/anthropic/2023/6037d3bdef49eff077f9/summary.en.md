---
article_id: 6037d3bdef49eff077f9
source_content_hash: be5345069d8a92c0d2d0dc68d4b515d434e08e470dc7b06ef0ebb731ae8e25ab
source_summary_hash: c4066b8187e0293eaf78741b19e97703fb8943d3f4f487986e48214a6e689417
generated_at: '2026-11-13T10:50:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: These units, called features, correspond to patterns (linear combinations)
  of neuron activations.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:22+00:00'
  input_hash: 7509a1a3f88644ceb71a95885993c19619e3e68e0f9f7b56a8c96b4537879e50
---

# Towards monosemanticity: Decomposing language models with dictionary learning

This research summary introduces "features"—linear combinations of neuron activations—as model analysis units more understandable than single neurons. In one Transformer language model, the authors decomposed a layer of 512 neurons into over 4,000 features corresponding to patterns like DNA sequences, legal language, and HTTP requests, many of which are hard to discover by observing neuron activations in isolation.

## Practical use

Provides a conceptual entry point for reading related dictionary learning research, helping to distinguish distributed activation patterns from single-neuron analysis.

## Evidence and limitations

The page contains only a brief summary without training configurations, evaluation procedures, or intervention results; experimental details from the associated paper cannot be supplemented, and findings cannot be extrapolated to large models.

[Source](https://www.anthropic.com/research/towards-monosemanticity-decomposing-language-models-with-dictionary-learning)
