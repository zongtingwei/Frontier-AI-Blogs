---
article_id: a51b48a9155ccfe70ab4
source_content_hash: d2795ca835b6c1caf9bdeaa20aca9df06acfc02ffdc712649485fd1599bbac20
source_summary_hash: 1a547d2b8bba0eeafe9358e8db730d56c02bfb81635d16adb9b5cd8642c47001
generated_at: '2026-11-13T10:50:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: This system card outlines the resulting mitigation stack, external
  red teaming efforts, evaluations, and ongoing research
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:04+00:00'
  input_hash: e523ed68147b82f49ec574f88e3e5cd8f5287b85dcff0b806f17ebf313fdb121
---

# Sora System Card

The system card describes Sora at the time accepting text, image, and video inputs to generate videos up to 1080p and 20 seconds, built on diffusion models, Transformers, and spacetime patch representations. It details training data filtering, input/output moderation, likeness restrictions, and safety and provenance measures including C2PA metadata, watermarks, and internal reverse search. The company reports over 15,000 generations in external red teaming, which informed protections against content involving minors, pornography, deepfakes, and election misinformation.

## Practical use

A reference for risk reviews of video generation products, helping check whether uploaded material, editing tool combinations, output moderation, and content provenance form layered defenses, and how red team findings translate into concrete measures.

## Evidence and limitations

Evaluations covered specific samples and attack scenarios, and election filter tests used synthetic prompts, so they are not overall safety rates in real environments. Some accuracy figures in the age-classification table are inconsistent with listed counts; the document acknowledges false positives, potential bias, and reliance on propagation context, and provenance measures do not guarantee misinformation is eliminated.

[Source](https://openai.com/index/sora-system-card)
