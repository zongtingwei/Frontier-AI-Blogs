---
article_id: 9446ae2c30ecd77ae19d
source_content_hash: b67140d5cdebc8de9250c28f7a39d55918f14ab7ff778508bf0e47b8c2a59947
source_summary_hash: 0d66c0cd17bc075f23bdfa6f36159a30612e852ddeb95ee5bcb6d7c62a3d1909
generated_at: '2026-11-16T12:49:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Seedream 2.0 also excels in Chinese-language tasks, achieving a 78%
  usability rate
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:49:04+00:00'
  input_hash: 79ee276f039877495bd8de50b599025610b5bcb1ac6dd0ae2c6ed07a99f5467d
---

# Doubao Text-to-Image Technical Report Released: Seedream 2.0's Data, Pre-training, and RLHF Workflow

The Doubao (Seed) team released a technical report in March 2025 detailing Seedream 2.0, a text-to-image model launched on Doubao APP and Jimeng in December 2024. The report covers a four-dimensional data architecture, LLM-based bilingual alignment, fusion of LLM and ByT5 encoders for text rendering, Scaling RoPE, and RLHF post-training with three specialized reward models. On Chinese tasks, the model achieved a 78% usability rate and a 63% perfect response rate for generated and rendered text.

## Practical use

Provides implementation details of data construction, pre-training, and RLHF for a bilingual text-to-image model, useful for image generation research and data engineering.

## Evidence and limitations

Metrics come from the team's own Bench-240 benchmark and self-reported evaluations; comparisons with other models reflect the report at the time, not independent third-party verification.

[Source](https://seed.bytedance.com/en/blog/doubao-text-to-image-technical-report-released-full-disclosure-of-data-processing-pre-training-and-rlhf-workflow)
