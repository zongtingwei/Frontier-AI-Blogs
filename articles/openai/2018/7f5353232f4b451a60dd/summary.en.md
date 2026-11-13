---
article_id: 7f5353232f4b451a60dd
source_content_hash: 1c7a5641a3fe7cfd4709189d29a67f8b739a877f7be6992cd0672048d73c3588
source_summary_hash: f6b82bf84e8f84a783b3643782d076e649c6fc79542df74d449c26c2f20e7625
generated_at: '2026-11-13T10:51:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We need to select the best type system and parameters such that disambiguation
  accuracy is maximized.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: 2a324aaa76c3e78c7d259d0136fd3ecf6c8bec8d038b7f5e69495bb2c242cab3
---

# Discovering types for entity disambiguation

The article uses roughly one hundred automatically discovered, non-mutually-exclusive types to disambiguate which entity a mention refers to: supervised data is constructed from Wikipedia links and Wikidata category relations, a neural network predicts types from context, and entities are ranked combined with link frequency. The team reported accuracies of 94.88% on CoNLL (YAGO) and 90.85% on TAC KBP 2010, exceeding the existing results listed in the paper.

## Practical use

Offers a concrete scheme for entity linking combining knowledge graphs, type prediction, and probabilistic inference; the type representation also supports adding new entities by specifying their category memberships.

## Evidence and limitations

Results are limited to the listed datasets; link frequency is noisy and requires heuristic correction, and the type system was discovered from a small Wikipedia subset. The accuracy upper bound under perfect type prediction is an idealized estimate, not an actual model result.

[Source](https://openai.com/index/discovering-types-for-entity-disambiguation)
