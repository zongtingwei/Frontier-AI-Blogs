---
article_id: 6f2250984975a223cf08
source_content_hash: f4dda60078aa3e88de1cc85698dc24f9179cc9ebcabe2a2414e8ac9bf2062e22
source_summary_hash: 1e7323fbdb38160baa70f405ba9ae5ff26cd3d7921ac012205c394878e647872
generated_at: '2026-11-16T11:12:20+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: During its training, AlphaZero learned to recognise patterns in tasks
  coming into the data centers
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:20+00:00'
  input_hash: 39f7b2f0532bffbdfdd19075f221726314ea2ec68d6c52f5b6a7891543c3838e
---

# MuZero, AlphaZero, and AlphaDev Optimize Computer Systems

The blog reviews reinforcement-learning applications to computing: circuit neural networks combined with simulated annealing produced the best solutions for 82% of problems in the IWLS 2023 contest. In experimental Borg trials, AlphaZero reduced the proportion of underused data-center hardware by up to 19%, while MuZero reduced YouTube bitrate by 4% without compromising visual quality. AlphaDev’s sorting algorithms improved efficiency by 70% for short sequences and about 1.7% for sequences above 250,000 elements relative to the then-current C++ library; its hashing algorithm improved efficiency by 30% for 9–16-byte data-center functions, with code contributed to LLVM and Abseil.

## Practical use

The cases provide concrete reference points for chip design, data-center scheduling, video encoding, and fundamental algorithm optimization, including their distinct search and deployment approaches.

## Evidence and limitations

The figures are official reports from different tasks, and the circuit and data-center work includes early research and experimental trials, so they do not establish a unified general-purpose optimization capability. Speedups also depend on the stated sequence lengths, function ranges, and baselines.

[Source](https://deepmind.google/blog/muzero-alphazero-and-alphadev-optimizing-computer-systems)
