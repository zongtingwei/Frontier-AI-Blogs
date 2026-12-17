# BFS-Prover: Improving Formal Theorem Proving with Best-First Tree Search

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-02-25

The blog introduces BFS-Prover from the Doubao Foundation Model team, which combines a large language model with best-first tree search. It uses expert iteration with adaptive data filtering, direct preference optimization based on negative Lean4 compiler feedback, and length normalization to support exploration of deeper paths. The team reports 70.83% accuracy on MiniF2F under a fixed compute budget and 72.95% in cumulative evaluation, along with proofs of several IMO problems in the benchmark; the paper and model were released at the time.

## Practical use

It provides a concrete design and benchmark comparison for studying whether a simpler search architecture can replace Monte Carlo tree search and value functions, as well as for applying expert iteration, negative-feedback training, and long-chain proof search.

## Evidence and limitations

These are team-reported benchmark results on MiniF2F and do not establish performance in other mathematical domains or on undergraduate- and graduate-level theorems. The IMO examples are formal proofs within the benchmark, not evidence of open-ended mathematical research capability.

[Source](https://seed.bytedance.com/zh/blog/seed-research-%E5%BD%A2%E5%BC%8F%E5%8C%96%E6%95%B0%E5%AD%A6%E6%8E%A8%E7%90%86%E6%96%B0-sota-bfs-prover-%E6%A8%A1%E5%9E%8B%E6%9C%80%E6%96%B0%E5%BC%80%E6%BA%90)
