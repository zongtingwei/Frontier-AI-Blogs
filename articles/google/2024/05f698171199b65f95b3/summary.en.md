---
article_id: 05f698171199b65f95b3
source_content_hash: 3afa00f6e16f5f99c81b07b122335727d5a180edd42a62090de2002cf6b9ae84
source_summary_hash: 0a6434ae14b0f5dabc50e9b3241205d6b5790c3400b409ebcc5ebaaefe1eec4c
generated_at: '2026-11-16T11:12:22+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Building upon this research, our latest speech generation technology
  can produce 2 minutes of dialogue
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:22+00:00'
  input_hash: a6d698b6b6c33a1cca230054ab8432c331cd4a03311e6695e2464661a53139de
---

# Advances in Long-Form Multi-Speaker Speech Generation

After reviewing SoundStream, AudioLM, and SoundStorm, the blog introduces its then-latest model: given a dialogue script and speaker-turn markers, it could generate two minutes of dialogue in under three seconds on one TPU v5e in a single inference pass, more than 40 times faster than real time. A new codec compressed audio to as little as 600 bits per second, while hierarchical acoustic tokens and a specialized Transformer handled sequences exceeding 5,000 tokens. Training used hundreds of thousands of hours of speech followed by fine-tuning on a smaller, high-quality dialogue dataset, and SynthID watermarked non-transient generated audio.

## Practical use

It provides a technical reference for long-audio codecs, long-sequence modeling, speaker switching, and watermarking, connected to the then-current NotebookLM Audio Overviews and Illuminate use cases.

## Evidence and limitations

The speed result is an official measurement on a specific TPU, and generation requires an existing script and turn markers; no independent naturalness or consistency evaluation is supplied. Fluency, acoustic quality, fine-grained prosody control, and video integration remained future work.

[Source](https://deepmind.google/blog/pushing-the-frontiers-of-audio-generation)
