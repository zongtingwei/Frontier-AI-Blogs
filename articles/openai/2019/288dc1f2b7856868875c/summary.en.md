---
article_id: 288dc1f2b7856868875c
source_content_hash: 0d725904f4288b20e2cde0e5a8bcc746c8541e80d20e8cb4994a5916982163ce
source_summary_hash: 92ed6f393b2c71df24bbea35d0a0dc3f74c998cd700f03ba179a13ab41bb82cb
generated_at: '2026-12-19T06:35:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: sets new records at predicting what comes next in a sequence
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:18+00:00'
  input_hash: 6d74e2411b73524b9003985314f033adb37903e58a532520df2e8407dbcc04fe
---

# Generative Modeling with Sparse Transformers

The blog introduces the Sparse Transformer, which reduces self-attention from O(N²) to O(N√N) via sparse attention and lowers memory use by recomputing attention matrices from checkpoints during backpropagation, enabling modeling of previously intractable long sequences. It achieved then-leading density estimation results on CIFAR-10 (2.80 bits/dim), Enwik8 (0.99 bits/byte), and ImageNet 64x64 (3.44 bits/dim), generating image infilling, unconditional image samples, and roughly 5 seconds (65,000 length) of raw classical music audio. The authors also open-sourced block-sparse kernels for efficient blocked sparse operations on GPUs, along with example code.

## Practical use

Explains how sparse attention (strided and fixed two-dimensional factorization patterns) and checkpoint recomputation reduce memory, with open-source GPU kernels and example code for reproduction or applying sparse attention to one's own long-sequence tasks; benchmark comparison tables help evaluate density modeling methods of that time.

## Evidence and limitations

Results were benchmark reports as of the blog's publication, a technical record of that period; the model was trained with a maximum likelihood objective, and sampling without temperature adjustment may produce unrealistic samples. The blog notes that autoregressive generation remains impractical for very high-resolution images or video, and the sparse patterns were only an initial exploration.

[Source](https://openai.com/index/sparse-transformer)
