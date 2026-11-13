---
article_id: 288dc1f2b7856868875c
source_content_hash: bc8f3b8e356310d9d0bfc5475a9cfe779201969ef55adfa0987c2a75f4fc0113
source_summary_hash: f03613980746c1ee0927541c4bd3db1a30b2b1e7c3f0a95182d3257858798ae8
generated_at: '2026-11-13T10:56:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We instead use sparse attention patterns, where each output position
  only computes weightings from a subset of input positions.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:13+00:00'
  input_hash: 7f000c29090d19d6f5f4215d1a97435402f550cb29cc73f19e53d640bd01ab20
---

# Generative modeling with sparse transformers

The article introduces the Sparse Transformer, which uses sparse attention to reduce computational complexity from O(N²) to O(N√N), combined with backpropagation recomputation and training adjustments to handle longer sequences. Officially reported results on image and text density modeling show CIFAR-10 and ImageNet 64 outperforming the baselines listed in the paper's table, while Enwik8 matches the best value in that table. The work also demonstrates image completion and generation of roughly five seconds of raw audio, and releases related GPU kernels and example attention functions.

## Practical use

Offers design references for long-sequence models on attention sparsification, recomputation for memory savings, and structural inductive biases, and shows a generative modeling approach spanning multiple data types.

## Evidence and limitations

Density estimation metrics do not equal perceptual quality or general understanding ability; some unconditional samples still show anomalies, and the authors explicitly consider autoregressive generation of ultra-high-resolution images and video still impractical.

[Source](https://openai.com/index/sparse-transformer)
