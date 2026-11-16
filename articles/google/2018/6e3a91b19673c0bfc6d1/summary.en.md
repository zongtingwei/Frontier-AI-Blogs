---
article_id: 6e3a91b19673c0bfc6d1
source_content_hash: efdd787f33f1c6eb76be2ee2f1af8a6e75253f93fbcf4490ae838946faa6b1f8
source_summary_hash: 4e0ae11c3e793382f269394c77533c789ba23ffd22446e4d11ddbff612a67f89
generated_at: '2026-11-16T11:12:00+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: this approach achieves superior audio classification compared to teacher-student
  supervision
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:00+00:00'
  input_hash: c6cdcf798b24b55acf298b676feb052235f2353d7d88b516d0e419ffb8991753
---

# Learning Sounding Objects from Unlabelled Video

The research jointly trained visual and audio networks from scratch using audio-visual correspondence (AVC), a binary classification task. AVE-Net aligned the two embedding types to learn semantics and support cross-modal retrieval, setting then-state-of-the-art results on two sound-classification benchmarks. AVOL-Net additionally used multiple-instance learning to compare an audio embedding with regional image descriptors, localising sounding objects without labels while processing frames independently, without motion information or temporal smoothing.

## Practical use

It provides self-supervised architectures for sound classification, image-to-audio or audio-to-image retrieval and sounding-object localisation using large collections of unlabelled videos.

## Evidence and limitations

The conclusions are limited to the audio-visual tasks and benchmarks in the papers; uses in reinforcement learning and other multimodal problems are potential directions without corresponding validation in the blog.

[Source](https://deepmind.google/blog/objects-that-sound)
