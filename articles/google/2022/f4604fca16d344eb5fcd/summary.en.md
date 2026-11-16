---
article_id: f4604fca16d344eb5fcd
source_content_hash: 676a2d71709a00e16a7e4f5b9963695dd0d402e09d1b02818498c3c3ae9784ed
source_summary_hash: 16bebed2a94093646d5e177e173a33a2727c98fbf0de9408e47cacd256fb53b0
generated_at: '2026-11-16T11:06:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: SVO-Probes includes 48,000 image-sentence pairs and tests understanding
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:31+00:00'
  input_hash: c9ce21022008774c51b3758840925eb11e5d229a08a43a7c7db5cccd6e146d18
---

# Probing Image-Language Transformers for Verb Understanding (SVO-Probes)

This DeepMind blog post introduces the SVO-Probes dataset with 48,000 image-sentence pairs covering more than 400 verbs; each sentence is split into a <Subject, Verb, Object> triplet and paired with negative images differing in only the subject, verb, or object, isolating where models fail. Testing shows a standard multimodal transformer reaches only 64.3% overall accuracy (chance is 50%), with verbs at 60.8%, well below subjects (67.0%) and objects (73.4%).

## Practical use

Provides a ready benchmark for evaluating fine-grained verb understanding in multimodal models and diagnosing weaknesses in subject/verb/object matching; dataset and model code are on GitHub for replication and comparison.

## Evidence and limitations

Conclusions are limited to this probe setup; negatives differ in only one triplet component, unlike negatives in standard retrieval tasks; experiments cover the multimodal transformers of that time, not other architecture families.

[Source](https://deepmind.google/blog/probing-image-language-transformers-for-verb-understanding)
