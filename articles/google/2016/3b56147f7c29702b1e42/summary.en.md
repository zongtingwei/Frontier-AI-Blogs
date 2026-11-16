---
article_id: 3b56147f7c29702b1e42
source_content_hash: 486e1d856b135cb4476a7f01555892198a36b75035a7175329f1e5647ccf7f05
source_summary_hash: c92aa10e1ab9011abedf3f29c67e00438eff53606fc78d895d8fbf78e5f80394
generated_at: '2026-11-16T11:05:45+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: saves 95% of memory usage while using only one third more time per
  learning step
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:45+00:00'
  input_hash: 3378864ba2bff712aaa2cf4aa5650f61f2193c43873b17c79edf0f22e1fe0ecf
---

# DeepMind Papers @ NIPS 2016 (Part 2): sequence models, learned optimizers, and unsupervised 3D

The second of the NIPS 2016 paper previews, covering six papers: sequential neural models with stochastic layers that combine RNNs and stochastic state space models for filtering and smoothing; casting optimization algorithm design as a learning problem, with learned optimizers outperforming hand-designed ones and generalizing to similar new tasks; an online sequence-to-sequence model using partial conditioning that emits outputs before reading the full input; memory-efficient BPTT via dynamic programming, saving 95% memory on length-1000 sequences at one-third more time per step; conceptual compression with a sequential convolutional VAE performing comparably to JPEG and JPEG 2000; and generative models learning 3D structure from 2D images with no ground-truth 3D labels.

## Practical use

Offers method overviews and links for researchers in sequence modeling, meta-learned optimizers, online transcription, RNN memory optimization, generative compression, and single-view 3D inference.

## Evidence and limitations

These are brief conference previews with results as reported at the time; details and applicability require the original papers.

[Source](https://deepmind.google/blog/deepmind-papers-nips-part-2)
