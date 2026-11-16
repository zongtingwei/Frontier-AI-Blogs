---
article_id: bfd0435f20ca355dd154
source_content_hash: 449ab577a43cf7198238c722119faa813bb8a1bdc5445df40966abaae6618c0a
source_summary_hash: a0a1a22772a3c789dfba3bba9d45f81d34cc6b47c787dd2491cdfa309d3c48ab
generated_at: '2026-11-16T11:20:50+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we looked at the 670 stars that were already known to host two or more
  exoplanets.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:20:50+00:00'
  input_hash: 5adebe4651fb17a243a3f3fae92a65d24da38342c75667b0c51be30bed70b4f7
---

# Searching Kepler Data with Machine Learning to Discover Two Exoplanets

The blog described researchers training a TensorFlow model on more than 15,000 labeled Kepler signals to distinguish planets from signals caused by sources such as starspots and binary stars, achieving 96% classification accuracy on previously unseen test signals. The team then searched 670 stars already known to host at least two exoplanets and reported discovering Kepler 80g and Kepler 90i; the latter made Kepler 90 the first known eight-planet system outside our own at the time.

## Practical use

Illustrates a workflow from labeled-signal classification to searching a restricted stellar sample, providing a methodological reference for screening candidate signals in large astronomical datasets.

## Evidence and limitations

The 96% figure is test-signal classification accuracy, not a new-planet discovery rate. The actual search was limited to 670 known multiplanet host stars, and the article does not detail the test-set composition or the procedures used to validate the new planets.

[Source](https://blog.google/innovation-and-ai/products/hunting-planets-machine-learning)
