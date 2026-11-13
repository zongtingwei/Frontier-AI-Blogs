---
article_id: 5019b9256d83a04c46e7
source_content_hash: e8f42502fb9a6d04bf7ca1b19b370a14e996912b611aca2bf8c5e388c71d361c
source_summary_hash: c62eceaf59219a734d8a079fecf2f7b44b35075ca6977faa67af367aa574417c
generated_at: '2026-11-13T10:50:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We successfully extracted millions of features from the middle layer
  of Claude 3.0 Sonnet
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:20+00:00'
  input_hash: b0c0679786c01d83f083f1d7808f1b70e3fb4df566ab4c5022ee47913616ecdc
---

# Mapping the Mind of a Large Language Model

Anthropic reports using dictionary learning to extract millions of features from the middle layer of Claude 3 Sonnet, covering entities, abstract concepts, and safety-related behaviors, some of which respond across languages and images. By amplifying features such as the Golden Gate Bridge, scam emails, and sycophancy, the researchers observed corresponding output changes, showing these features are not merely correlated with input concepts but causally influence model behavior in experiments.

## Practical use

Offers examples for understanding superposition, feature similarity, and activation steering, and serves as a research reference for monitoring dangerous behaviors and analyzing safety training effects.

## Evidence and limitations

The features found cover only part of the concept space, full extraction is computationally expensive, and the underlying circuits are not yet understood. The existence of a dangerous-content feature does not mean the model would usually enact that behavior, and actual safety benefits remain unverified.

[Source](https://www.anthropic.com/research/mapping-mind-language-model)
