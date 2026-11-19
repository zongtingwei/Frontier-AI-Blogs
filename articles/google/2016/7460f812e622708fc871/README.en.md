# Memory-Efficient Backpropagation Through Time

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/1e3860b8d62c615f591e767045b428949e33aa6f16d2a058f3f1ecaf2e14e3a9.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2016-06-10

The report presents an algorithm that reduces memory consumption in BPTT training of recurrent neural networks. Its core idea is dynamic programming to find the optimal trade-off between caching intermediate results and recomputation, fitting almost any user-specified memory budget while minimizing compute cost. Three variants are given—BPTT-HSM (storing hidden states only), BPTT-ISM (internal states only), and BPTT-MSM (hybrid)—all using divide-and-conquer recursion. Theoretically, it bounds BPTT-HSM by C(t,m) ≤ mt^(1+1/m), with C(t,m) ≤ (a+1)t for short sequences. Experiments with 256-to-256 LSTMs (batch size 64) measured execution time: at sequence length 1000 it saves 95% of memory with only about one third more time per iteration than standard BPTT. Compared to Chen et al.'s √t algorithm, it uses less memory at the same compute cost, and BPTT-MSM is guaranteed no worse than that strategy. The appendix includes pseudocode, proofs, and an extension to chain-like deep feedforward networks (the DP needs a 3D array, which may be impractical for long sequences).

## Practical use

Provides a provably optimal memory-compute trade-off strategy for training long-sequence RNNs on limited GPU memory; the execution strategy can be precomputed once for any memory budget, and the appendix pseudocode is directly usable for implementation. The extension section also covers applicability to chain-structured deep networks.

## Evidence and limitations

The compute cost theory counts only forward operations, while actual runtime is also affected by backward operations. Measurements are based on a single LSTM configuration (256 input/output, batch 64), with no other architectures or task performance covered; policy solving is O(t·m), the deep-network extension requires a 3D array and may be impractical beyond hundreds of layers; findings are as of the 2016 report.

[Source](https://arxiv.org/pdf/1606.03401)
