---
article_id: 9cedaf08061ba8cfb95f
source_content_hash: 85333d5428c976aac5a2e45a34c379f47266b313b9425f2e17b8a6fb4961dd82
source_summary_hash: ef4a030e49635001d437605af1b6f168868ffc9d5b99f7dae129e252d65bf5be
generated_at: '2026-11-13T10:50:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We find a strong double descent phenomenon, in which repeated data
  can lead test loss to increase
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:23+00:00'
  input_hash: ee41add6a33ff88f3a4c3fd8fa51a2df527ab20ad8a65618f1bb4b9efcfece2e
---

# Scaling laws and interpretability of learning from repeated data

Researchers trained language models on data that is mostly unique with a small portion repeated many times, finding a pronounced double-descent phenomenon: certain repetition frequencies cause test loss to rise mid-training. In one example, repeating 0.1% of the data 100 times degraded an 800M-parameter model to the performance of a 400M-parameter model. They also observed damage to generalization-related structures such as copying ability and induction heads, proposing that memorization occupying model capacity may explain the degradation.

## Practical use

Provides a reference for evaluating data deduplication and reweighting strategies for high-quality samples, and links performance changes to internal model mechanisms.

## Evidence and limitations

Capacity being consumed by memorization is the authors' proposed mechanistic hypothesis, not an established universal causal explanation; the degree of degradation depends on the repetition frequencies and training setup in the experiments.

[Source](https://www.anthropic.com/research/scaling-laws-and-interpretability-of-learning-from-repeated-data)
