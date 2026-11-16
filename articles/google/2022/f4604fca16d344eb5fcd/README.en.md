# Probing Image-Language Transformers for Verb Understanding (SVO-Probes)

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-02-23

This DeepMind blog post introduces the SVO-Probes dataset with 48,000 image-sentence pairs covering more than 400 verbs; each sentence is split into a <Subject, Verb, Object> triplet and paired with negative images differing in only the subject, verb, or object, isolating where models fail. Testing shows a standard multimodal transformer reaches only 64.3% overall accuracy (chance is 50%), with verbs at 60.8%, well below subjects (67.0%) and objects (73.4%).

## Practical use

Provides a ready benchmark for evaluating fine-grained verb understanding in multimodal models and diagnosing weaknesses in subject/verb/object matching; dataset and model code are on GitHub for replication and comparison.

## Evidence and limitations

Conclusions are limited to this probe setup; negatives differ in only one triplet component, unlike negatives in standard retrieval tasks; experiments cover the multimodal transformers of that time, not other architecture families.

[Source](https://deepmind.google/blog/probing-image-language-transformers-for-verb-understanding)
