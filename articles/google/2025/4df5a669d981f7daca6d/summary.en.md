---
article_id: 4df5a669d981f7daca6d
source_content_hash: 43d4829f19cc4d70708b2ab08cca15e7931cc4b5a99df7f6ccf5069d479feb93
source_summary_hash: 1e35f8d6fbe96f06db52089b5551f54332b148b241c9b0fc0f6a2126831dec31
generated_at: '2026-11-16T11:12:34+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: It can disentangle complex acoustic scenes over thousands or even millions
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:34+00:00'
  input_hash: a460294e7c56efc8a0c4ac7b67fd9b64bd72a12bfddf98cdeeca908b892a5f9c
---

# Perch Update: Analyzing Endangered-Species Sounds with a Bioacoustic Model

The blog introduces the then-new open release of Perch, trained on nearly twice as much data and covering mammals, amphibians, and anthropogenic noise in addition to birds. The team reports improved bird-species predictions and better adaptation to underwater environments such as coral reefs. Combined with vector search and active learning, it can build classifiers from a single sound example; the initial version had over 250,000 downloads, and the LOHE Bioacoustics Lab reported finding honeycreeper sounds nearly 50 times faster than with its usual methods.

## Practical use

It supports large-scale audio screening, low-data species classifier development, and studies of individual or juvenile calls, reducing manual listening effort for endangered-bird and coral-reef monitoring.

## Evidence and limitations

The claim that high-quality classifiers can be created in under an hour comes from work on birds and coral reefs and does not establish performance for every species or environment. The speedup and download figures are project or partner reports, and results from the initial version do not directly demonstrate the new model's performance.

[Source](https://deepmind.google/blog/how-ai-is-helping-advance-the-science-of-bioacoustics-to-save-endangered-species)
