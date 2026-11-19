---
article_id: 7460f812e622708fc871
source_content_hash: 7ad490494ec6189eb156e07b45e6f87ce134b659632d4ea72c36936e1292661b
source_summary_hash: a02ccd9cf270e4ff26679c9aeb36c8d730f41bb3c2ab6a570e34b51a81374514
generated_at: '2026-11-19T05:33:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: saves 95% of memory usage while using only one third more time
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:34:17+00:00'
  input_hash: 3c31d9a7f7ead3cf5a414e9acb96eb5b37fab340a4f146d7d6f79aa0308ca64f
---

# Memory-Efficient Backpropagation Through Time

The report presents an algorithm that reduces memory consumption in BPTT training of recurrent neural networks. Its core idea is dynamic programming to find the optimal trade-off between caching intermediate results and recomputation, fitting almost any user-specified memory budget while minimizing compute cost. Three variants are given—BPTT-HSM (storing hidden states only), BPTT-ISM (internal states only), and BPTT-MSM (hybrid)—all using divide-and-conquer recursion. Theoretically, it bounds BPTT-HSM by C(t,m) ≤ mt^(1+1/m), with C(t,m) ≤ (a+1)t for short sequences. Experiments with 256-to-256 LSTMs (batch size 64) measured execution time: at sequence length 1000 it saves 95% of memory with only about one third more time per iteration than standard BPTT. Compared to Chen et al.'s √t algorithm, it uses less memory at the same compute cost, and BPTT-MSM is guaranteed no worse than that strategy. The appendix includes pseudocode, proofs, and an extension to chain-like deep feedforward networks (the DP needs a 3D array, which may be impractical for long sequences).

## Practical use

Provides a provably optimal memory-compute trade-off strategy for training long-sequence RNNs on limited GPU memory; the execution strategy can be precomputed once for any memory budget, and the appendix pseudocode is directly usable for implementation. The extension section also covers applicability to chain-structured deep networks.

## Evidence and limitations

The compute cost theory counts only forward operations, while actual runtime is also affected by backward operations. Measurements are based on a single LSTM configuration (256 input/output, batch 64), with no other architectures or task performance covered; policy solving is O(t·m), the deep-network extension requires a 3D array and may be impractical beyond hundreds of layers; findings are as of the 2016 report.

[Source](https://arxiv.org/pdf/1606.03401)
