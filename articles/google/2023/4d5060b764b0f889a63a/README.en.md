# AlphaDev Discovers Faster Sorting Algorithms

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-06-07

This DeepMind blog introduces AlphaDev, a reinforcement learning system based on AlphaZero that turns sorting into a single-player 'assembly game' and searches for algorithms from scratch at the low-level assembly instruction level. The discovered sorting algorithms made the LLVM libc++ sorting library up to 70% faster for shorter sequences (3-5 elements) and about 1.7% faster for sequences exceeding 250,000 elements; applied to the 9-16 byte range of a hashing function, AlphaDev found an algorithm 30% faster, which was released into the open-source Abseil library. The blog also describes the 'AlphaDev swap and copy moves', instruction sequences that each save a single instruction.

## Practical use

Shows how reinforcement learning can optimize fundamental algorithms at the assembly level and illustrates novel instruction sequences like swap and copy moves; useful for algorithm optimization and low-level compiler-related development.

## Evidence and limitations

The speedup figures are DeepMind's reports in specific test scenarios, and real-world gains depend on usage. The blog notes that optimizing in assembly space becomes limited as algorithms grow, and the team was then exploring optimizing directly in high-level languages like C++.

[Source](https://deepmind.google/blog/alphadev-discovers-faster-sorting-algorithms)
