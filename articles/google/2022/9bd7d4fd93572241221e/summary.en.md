---
article_id: 9bd7d4fd93572241221e
source_content_hash: 5bc8fbac25fee7c275749f61eb18f98e18240177c8c4e49d7063644881073096
source_summary_hash: d0c750e34e415dfe8d5a3153194039d31fc3f6d3c0ba9df4b5550149319a8aa1
generated_at: '2026-11-16T11:12:05+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: First, we converted the problem of finding efficient algorithms for
  matrix multiplication into a single-player game.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:05+00:00'
  input_hash: aa5f1714f1f94c5acdfdd7867a3b81be6bfa29cd0cfe1094c3309c1560038dc6
---

# AlphaTensor Discovers Matrix-Multiplication Algorithms with Reinforcement Learning

The blog introduces AlphaTensor, published in Nature, which turns the search for efficient matrix-multiplication algorithms into a single-player game that zeroes out a three-dimensional tensor and learns through reinforcement learning from scratch. It rediscovered Strassen's algorithm and improved on existing methods for many matrix sizes; in one example, multiplying 4×5 and 5×5 matrices required 76 multiplications rather than the then-best 80. When optimised for Nvidia V100 GPUs and Google TPU v2, its algorithms multiplied large matrices 10–20% faster than commonly used algorithms on the same hardware.

## Practical use

It demonstrates how provably correct algorithm discovery can be framed as reinforcement learning and informs complexity research, hardware-specific optimisation, and automated algorithm search for other fundamental computational tasks.

## Evidence and limitations

The speed results are limited to the tested matrices, algorithms, and two hardware types, and the 76-multiplication example does not represent every size; no general asymptotic-complexity answer is provided. Energy use, numerical stability, and applications to other computational tasks are future possibilities rather than demonstrated benefits.

[Source](https://deepmind.google/blog/discovering-novel-algorithms-with-alphatensor)
