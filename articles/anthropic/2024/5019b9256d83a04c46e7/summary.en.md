---
article_id: 5019b9256d83a04c46e7
source_content_hash: b37372e3e4f0f83e9f28641f3669ed077bd849af9817ace25ed9da9d7e3e8891
source_summary_hash: 697aebcde0350df5f9e3fb2ff7c15561cbb32a47449c1a1052673eb976d82517
generated_at: '2026-11-16T06:36:47+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We successfully extracted millions of features from the middle layer
  of Claude 3.0 Sonnet
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:38:04+00:00'
  input_hash: 486de3f491b4ef2444c0026fd940af0f163936cfda739fc776e6ca22972c72de
---

# Mapping Claude 3 Sonnet’s internal concepts with interpretable features

Anthropic reports scaling dictionary learning to Claude 3.0 Sonnet and extracting millions of interpretable features from its middle layer, covering entities, abstract concepts, and safety-related behaviors, with some features activating across languages and images. Measuring distances between features using neuron activation patterns revealed some semantic relationships among nearby features. In experiments, artificially amplifying features related to the Golden Gate Bridge, scam emails, or sycophancy changed the model’s responses, providing causal evidence that these features help shape behavior.

## Practical use

The work offers methods for studying internal concept representations and analyzing behavior through feature interventions. It also suggests research directions for using safety-related features to monitor deception, reduce bias, and inspect risks remaining after training.

## Evidence and limitations

The extracted features cover only a small fraction of the concepts the model has learned, complete extraction with current methods would be prohibitively expensive, and identifying features does not yet explain the computational circuits they participate in. Behavior under artificial intervention does not represent how the model would normally respond, and whether these methods can improve safety in practice remains unverified.

[Source](https://www.anthropic.com/research/mapping-mind-language-model)
