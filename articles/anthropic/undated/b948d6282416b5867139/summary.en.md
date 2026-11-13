---
article_id: b948d6282416b5867139
source_content_hash: 1d426becaccb9ad0e4053bcea41e4dfe87431fd04389aa2510f9743ae2211800
source_summary_hash: 030a20f4816404df0fb57d107029f380bff6109bbd87461c5b000fa14df5b02e
generated_at: '2026-11-13T10:56:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Two layer attention-only transformers can implement much more complex
  algorithms using compositions of attention heads.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:19+00:00'
  input_hash: 3f53b68b2844f8c401ad56e297dc90f13b5b9e484ea14138325fc1dd4c5310f4
---

# A Mathematical Framework for Transformer Circuits

Starting from zero- and two-layer attention-only models, the paper rewrites the Transformer as a sum of end-to-end paths propagated along the residual stream, distinguishing QK circuits (which determine attention patterns) from OV circuits (which determine information movement and output influence). It interprets one-layer models as combinations of bigrams and skip-trigrams, and shows how two-layer models compose attention heads into induction heads that predict the next token based on prior occurrences in context. Random repeated-sequence experiments and path ablations support these mechanistic explanations.

## Practical use

Provides concrete methods for mechanistic interpretability research: extracting token relationships from weights, distinguishing Q/K/V compositions, and testing mechanistic hypotheses via freezing attention patterns and path ablation.

## Evidence and limitations

Evidence comes mainly from small models without MLPs, and the math simplifies factors like layer normalization, so it does not fully explain large language models. Positive eigenvalues are only supporting evidence for copying behavior, not sufficient proof.

[Source](https://transformer-circuits.pub/2021/framework/index.html)
