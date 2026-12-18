---
article_id: f0d270fbca2eedeae418
source_content_hash: 71d6ca4b9076e96521f10281b1c00bb7f13a356be9acd21d4d3515fb3e219be9
source_summary_hash: 262688598063608e75f1b270a095f19bef1f4a31675575dbff65299ad27db54c
generated_at: '2026-12-18T01:59:30+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: these kernels can run orders of magnitude faster than cuBLAS or cuSPARSE
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:45+00:00'
  input_hash: 19cc9fe7924bc176a3b31e4dec2547ce19b57b0d935ded7c33ff288a19a2f693
---

# Block-sparse GPU kernels

OpenAI released high-performance GPU kernels for block-sparse weight networks, supporting fully connected and convolutional layers (sparsity only on input/output feature dimensions), optimized for 8x8, 16x16, and 32x32 block sizes, with compute and storage cost proportional to the number of nonzero blocks. The authors report that on an NVIDIA Titan X Pascal with CUDA 8, 12288 hidden units, 32x32 blocks, and minibatch 32, the kernels achieve orders-of-magnitude speedups over cuBLAS and are faster than cuSPARSE. They used them to build small-world-connected LSTMs with nearly 20,000 hidden units (about 5x wider than a comparable dense parameter budget): IMDB document-level sentiment classification error dropped from 5.91% to 5.01%, character-level language modeling improved from 1.059 to 1.048 bits-per-character (~100M parameters), and PixelCNN++ with sparse convolutions improved CIFAR-10 from 2.92 to 2.90 bits-per-dimension.

## Practical use

Explains the GPU implementation approach for block-sparse linear algebra, the relationship between sparsity and speedup, and provides concrete experimental numbers for small-world sparse connections in wide LSTMs, sentiment representation learning, and image generative modeling, serving as a reference for sparse architecture design.

## Evidence and limitations

These are initial results the authors explicitly call 'promising but not conclusive'; speedup figures depend on the specific GPU, CUDA version, and test configuration of the time. Suggested research directions such as post-training pruning and learning sparse structures are recommendations, not validated conclusions.

[Source](https://openai.com/index/block-sparse-gpu-kernels)
