---
article_id: b4f131d2c0032d693234
source_content_hash: 1c3933380a2fc201bac34ff156099008d9d0b6f96fb52d37b864c7f13ea9379b
source_summary_hash: a560e354885e1fd0d9b480080c1592d31b8c114b2a9b9e5fa41e59c9254e0253
generated_at: '2026-11-16T13:05:03+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: a database that predicts the effects of every possible single nucleotide
  variant
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:05:03+00:00'
  input_hash: 9b59b84c955db7f21a9b9551c0268f8104fbec972fa6f667dc4b0c7632ba8c92
---

# AlphaGenome Atlas Maps Human DNA Variant Effects

The blog introduces AlphaGenome Atlas, a database that predicts the effects of every possible single-nucleotide variant in the human genome. Google used AlphaGenome to precompute regulatory impacts for about 9 billion single-letter genetic changes, producing a dataset of about 1 petabyte, and created the AlphaGenome Variant Impact (AVI) score to combine predictions for coding and non-coding regions. The blog gives examples in which AVI helped prioritize a DNM1 variant and, using data from more than 54,000 UK Biobank participants, identified 22% more non-coding genetic associations.

## Practical use

It can support prioritization of rare variants, study of non-coding regulatory effects, exploration of complex-trait associations, and initial web-based queries.

## Evidence and limitations

AVI is a model-prediction and research-prioritization metric, not clinical diagnostic or causal evidence. The variant interpretation and BMI associations in the examples require experimental or independent validation, and portal coverage and data-use conditions should be checked against the official service.

[Source](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/alphagenome-atlas)
