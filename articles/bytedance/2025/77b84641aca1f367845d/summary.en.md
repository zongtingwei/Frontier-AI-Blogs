---
article_id: 77b84641aca1f367845d
source_content_hash: a57f8e1a6fdd05c349a74490efe6d5bc8edbbcf8ee74268951a0ec2f72da3f77
source_summary_hash: ba88a9754846e991483eed51281de746ffaa0a9989c531eaf017af8e80038088
generated_at: '2026-12-17T05:37:25+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: 团队通过该成果发现，简单的 BFS 方法经过系统优化后，可在大规模定理证明任务中展现卓越性能与效率，无需复杂的蒙特卡洛树搜索和价值函数。
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:37:25+00:00'
  input_hash: 8a6faf39801cf3c8682cf0070126d9f5b15387fddf9624405dbd1c3ef110cc5d
---

# BFS-Prover: Improving Formal Theorem Proving with Best-First Tree Search

The blog introduces BFS-Prover from the Doubao Foundation Model team, which combines a large language model with best-first tree search. It uses expert iteration with adaptive data filtering, direct preference optimization based on negative Lean4 compiler feedback, and length normalization to support exploration of deeper paths. The team reports 70.83% accuracy on MiniF2F under a fixed compute budget and 72.95% in cumulative evaluation, along with proofs of several IMO problems in the benchmark; the paper and model were released at the time.

## Practical use

It provides a concrete design and benchmark comparison for studying whether a simpler search architecture can replace Monte Carlo tree search and value functions, as well as for applying expert iteration, negative-feedback training, and long-chain proof search.

## Evidence and limitations

These are team-reported benchmark results on MiniF2F and do not establish performance in other mathematical domains or on undergraduate- and graduate-level theorems. The IMO examples are formal proofs within the benchmark, not evidence of open-ended mathematical research capability.

[Source](https://seed.bytedance.com/zh/blog/seed-research-%E5%BD%A2%E5%BC%8F%E5%8C%96%E6%95%B0%E5%AD%A6%E6%8E%A8%E7%90%86%E6%96%B0-sota-bfs-prover-%E6%A8%A1%E5%9E%8B%E6%9C%80%E6%96%B0%E5%BC%80%E6%BA%90)
