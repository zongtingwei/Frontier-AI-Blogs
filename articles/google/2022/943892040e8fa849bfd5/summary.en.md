---
article_id: 943892040e8fa849bfd5
source_content_hash: 1780ad81973e94ff7a1db6bdee53b8c2b7ec0ff55edc4a6f6716b8368c736e2e
source_summary_hash: 00555d7f574884edf5c870d7661050b00beecb2f1965bb1a11495751ff9bdb4c
generated_at: '2026-11-16T11:21:14+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Over the last year, we’ve worked closely with PacBio to speed up DeepConsensus
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:14+00:00'
  input_hash: 921b4bb1c020f7aba48bf2a97d5c8ce8164e89953b22a03957baee5edee7d3d8
---

# PacBio Revio integrates DeepConsensus to improve genome sequencing data processing

The blog describes PacBio's direct integration of Google Health's DeepConsensus into the Revio sequencing system to improve genome assembly and genetic variant identification. The method adapts Transformer, originally developed primarily for language understanding, to process PacBio data that encodes DNA sequences through fluorescence, reducing the effects of sequencing noise in complex backgrounds. Google reported that an earlier research demonstration reduced sequencing errors by 42%; over the following year, the collaboration made DeepConsensus more than 500 times faster than its initial release and further increased the error reduction to 59%.

## Practical use

This provides a case study of integrating models with instruments in long-read sequencing research, illustrating how deep learning can improve sequence quality and how a research prototype can be accelerated for on-instrument execution.

## Evidence and limitations

The speed and error reductions are official reports; the blog does not detail the test data, hardware conditions or error-rate comparison baselines. Improvements in sequencing quality and variant identification do not establish clinical diagnostic benefits or treatment efficacy.

[Source](https://blog.google/innovation-and-ai/products/a-new-genome-sequencing-tool-powered-with-our-technology)
