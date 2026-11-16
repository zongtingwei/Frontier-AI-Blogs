# MuZero, AlphaZero, and AlphaDev Optimize Computer Systems

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-06-12

The blog reviews reinforcement-learning applications to computing: circuit neural networks combined with simulated annealing produced the best solutions for 82% of problems in the IWLS 2023 contest. In experimental Borg trials, AlphaZero reduced the proportion of underused data-center hardware by up to 19%, while MuZero reduced YouTube bitrate by 4% without compromising visual quality. AlphaDev’s sorting algorithms improved efficiency by 70% for short sequences and about 1.7% for sequences above 250,000 elements relative to the then-current C++ library; its hashing algorithm improved efficiency by 30% for 9–16-byte data-center functions, with code contributed to LLVM and Abseil.

## Practical use

The cases provide concrete reference points for chip design, data-center scheduling, video encoding, and fundamental algorithm optimization, including their distinct search and deployment approaches.

## Evidence and limitations

The figures are official reports from different tasks, and the circuit and data-center work includes early research and experimental trials, so they do not establish a unified general-purpose optimization capability. Speedups also depend on the stated sequence lengths, function ranges, and baselines.

[Source](https://deepmind.google/blog/muzero-alphazero-and-alphadev-optimizing-computer-systems)
