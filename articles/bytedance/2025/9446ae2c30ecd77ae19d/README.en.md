# Seedream 2.0 Text-to-Image Technical Report: Bilingual Alignment, Text Rendering, and RLHF

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-03-12

The Seedream 2.0 report discloses a four-layer data architecture, hierarchical annotation, and parallel ETL. It aligns Chinese-English semantics with a Decoder-Only LLM and combines LLM and ByT5 representations to handle textual meaning and glyph appearance respectively. DiT pretraining adds QK-Norm and Scaling RoPE, while post-training combines CT, SFT, prompt engineering, super-resolution, and RLHF with three reward-model types. Using its own Bench-240, the team reports 78% usability and a 63% fully correct response rate for generated Chinese text, alongside an eightfold increase in data-packaging speed.

## Practical use

The report supports study of bilingual semantic and cultural data construction, end-to-end text rendering, multi-resolution DiT training, and joint optimization of image-text alignment, aesthetic, and text-rendering reward models.

## Evidence and limitations

Most comparisons, efficiency figures, and quality results are team-reported. Bench-240 is internally constructed and some charts are normalized, so superiority across all prompts or commercial design tasks is not established; the December 2024 launch was a statement about that time.

[Source](https://seed.bytedance.com/en/blog/doubao-text-to-image-technical-report-released-full-disclosure-of-data-processing-pre-training-and-rlhf-workflow)
