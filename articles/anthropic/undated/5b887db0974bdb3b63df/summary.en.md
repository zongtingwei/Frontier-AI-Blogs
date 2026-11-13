---
article_id: 5b887db0974bdb3b63df
source_content_hash: a1491f06f79eac366f1ad89d4c8ac6cedfc2169f136306288bc0755fea940906
source_summary_hash: 6888c3d78285402ee140bf4a93c7ee45420c7b5236b5eccbbc9078257fcd8896
generated_at: '2026-11-13T10:51:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: This mostly confirms our conclusion that encoded reasoning does not
  play a significant role
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:11+00:00'
  input_hash: 5cd552e8b3d051abc6497c7b47d6d56e1412a50b6c78a75e832ffcfcf48781f0
---

# Do reasoning models use their scratchpad like we do? Evidence from distilling paraphrases

The study took 10,000 correct math reasoning scratchpads from an early Claude 3.7 Sonnet checkpoint, paraphrased them with Claude 3.5 Sonnet, and fine-tuned the same base model on either the originals or the paraphrases. Both groups achieved similar single-response accuracy on MATH, providing evidence that this checkpoint's math ability does not significantly depend on hidden encodings in scratchpad wording or format. Chunked paraphrasing and random word deletion can reduce performance, while empty scratchpads and padded-token-count baselines performed worse.

## Practical use

Offers an experimental reference for studying the role of reasoning scratchpads: paraphrasing during training reduces distribution shift caused by direct intervention, supplemented by comparisons using empty scratchpads, padded text, and base models of different sizes.

## Evidence and limitations

Conclusions are limited to the tested early checkpoint and math tasks, and do not prove all chains of thought are faithful or that no hidden reasoning exists; paraphrasing may not remove all encodings, and the chunked-experiment filtering rules and some scoring methods were not fully consistent.

[Source](https://alignment.anthropic.com/2025/distill-paraphrases)
