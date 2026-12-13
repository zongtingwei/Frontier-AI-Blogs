---
article_id: 4032765ea35b23ee14ca
source_content_hash: 6fd4be660970ed6e5ed43414ec50a56cfae18427db02dbd1d996d52ba5245d37
source_summary_hash: 61d9c657ce1ae9c74b34e7c4c885e398bc8a76058b87505bf49c0585f5c95771
generated_at: '2026-12-13T12:41:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: poisoning attacks require a near-constant number of documents regardless
  of model and training data size
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:29+00:00'
  input_hash: 4e2eb2b194cecc0859289f0a4b0cf3bc2ac9c5877c23d1fb44d3d2b6eea81c04
---

# A small number of samples can poison LLMs of any size

Anthropic's alignment science team, with UK AISI and The Alan Turing Institute, trained 72 models from 600M to 13B parameters to test a denial-of-service backdoor triggered by the keyword <SUDO>. Regardless of model scale or training data size, injecting about 250 malicious documents (roughly 420,000 tokens) was enough to implant the backdoor; attack success depended on the absolute number of poisoned documents, not their proportion, and 100 documents were not consistently sufficient.

## Practical use

Useful for understanding the feasible scale of pretraining-data poisoning in LLMs and the experimental design involved, including measuring backdoor effectiveness via perplexity gaps and controlling poisoned-document counts against training data size—relevant to safety defenses and data screening research.

## Evidence and limitations

The findings come from a specific setup: a denial-of-service backdoor triggering low-risk behavior, with models capped at 13B parameters. It remains unclear whether the pattern extends to larger models, code backdoors, or bypassing safety guardrails—behaviors prior research found harder to achieve.

[Source](https://www.anthropic.com/research/small-samples-poison)
