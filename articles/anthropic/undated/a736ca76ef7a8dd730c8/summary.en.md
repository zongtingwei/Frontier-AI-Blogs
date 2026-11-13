---
article_id: a736ca76ef7a8dd730c8
source_content_hash: dbe9052ecdb3938a0f52c2f124eb0379551188a432b954aea3e35fe3686c6358
source_summary_hash: 0b7d5a1269435cced38accfd306c562466a62635239b9040365517b86b0b838b
generated_at: '2026-11-13T10:51:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the similarity in active features (as measured by intersection-over-union,
  IoU) increases with increasing sample length.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:14+00:00'
  input_hash: a618ed49275a94a8beaf20498caaf33c41e43e278959329dec81bc1d6cc5f555
---

# Circuits Updates - September 2025

Re-examining cross-language feature representations, the article finds that the intersection-over-union (IoU) of active features rises with sample length. Comparing first and last sentences of corresponding English-French passages, last sentences show higher cross-language feature overlap; the same comparison on unrelated passages shows the opposite direction. These preliminary experiments support the interpretation that models form richer representations over longer context, rather than overlap increases being caused by spurious activations or semantically unrelated features.

## Practical use

Offers a reusable controlled design for cross-language representation research: compare first and last sentences of both corresponding and unrelated texts to judge how context length affects feature similarity metrics.

## Evidence and limitations

The authors explicitly frame this as preliminary experiments; the results support one interpretation but do not fully rule out other mechanisms. The first/last sentence experiments mainly involve English and French and cannot be directly generalized to all languages and models.

[Source](https://transformer-circuits.pub/2025/september-update/index.html)
