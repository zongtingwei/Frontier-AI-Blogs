---
article_id: f0d270fbca2eedeae418
source_content_hash: c2abb0515232c40b3d6479c5aed1788efd1d9f75b1ba47545898755335ba4944
source_summary_hash: 29f417c4eb71d183ba6fc1d9cc616b0d0af248025eda0bbae9f72d900515b1f1
generated_at: '2026-11-13T10:47:45+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: These initial results are promising but not definitive, and we invite
  the community to join us
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:07+00:00'
  input_hash: cdbec86357a2b52b9eab2827aa20ba886c2e28364f4460496efe9a81433e26bd
---

# Block-sparse GPU kernels

The article introduces optimized GPU kernels for block-sparse weights, supporting fully connected and convolutional layers, which skip computation on zero blocks to enable wider or deeper networks under fixed parameter and compute budgets. OpenAI reported that a sparse LSTM with similar parameter counts improved text generation and sentiment classification, reducing IMDB document-level error from the prior best of 5.91% to 5.01%, and a modified PixelCNN++ lowered bits per dimension on CIFAR-10 from 2.92 to 2.90. It also proposes follow-up directions such as pruning for speedup and learning sparse structure.

## Practical use

Offers implementation ideas and experimental cases for sparse architecture design, especially for studying relationships between network width, connectivity, and compute efficiency under a fixed parameter budget.

## Evidence and limitations

Speed comparisons are based on specified Titan X Pascal, CUDA 8, batch, and sparsity configurations and cannot be generalized to all hardware or end-to-end tasks; the image experiments changed network depth as well, and the authors explicitly call the initial results promising but not definitive.

[Source](https://openai.com/index/block-sparse-gpu-kernels)
