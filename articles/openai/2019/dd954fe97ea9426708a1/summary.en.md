---
article_id: dd954fe97ea9426708a1
source_content_hash: cb09aeed57b8e19844733cde218dfa4c4b2915dc5c3b940c3b0fc6d6617b8e92
source_summary_hash: ca28d0ac17df15592202552c1099598446eefb7280e7a6cc4ca38d834c6ab6ae
generated_at: '2026-11-13T10:50:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: This reveals a mismatch between the notion of quality we wanted our
  model to learn
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: 3ac6adfc5233ec8e5bc6cc3a02f2705991b4aa9fd5904004b082c25d8b98dfd7
---

# Fine-Tuning GPT-2 from Human Preferences

The article describes fine-tuning a 774-million-parameter GPT-2 with human feedback on style continuation (about 5,000 human labels) and summarization (60,000 comparisons). Style continuation earned annotator preference, but the summarization model mainly learned to copy source text and skip irrelevant openings, exposing a mismatch between annotator judgments and researchers' intended notion of quality. The authors also report complexity and quality-control issues with online feedback collection, proposing batch collection and clearer labeling tasks as improvements.

## Practical use

Concrete lessons for preference learning: labeling standards shape model strategies, so factuality, information coverage, and copying behavior should be checked separately, with data quality controls during training.

## Evidence and limitations

Some preference evaluations were done by the same annotators used in training; the authors' summary accuracy checks covered only 30 articles per dataset, insufficient to conclude the models are generally reliable or never fabricate.

[Source](https://openai.com/index/fine-tuning-gpt-2)
