---
article_id: 4d5060b764b0f889a63a
source_content_hash: 6bc271f345727accfba00a075869af3343a368680b5f9d64237ad47c92ce3826
source_summary_hash: fa50a769ee45be1103987f5401bd4a68e3a26fbdeb2f8e5ed74f560f65172930
generated_at: '2026-11-16T11:07:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: up to 70% faster for shorter sequences and about 1.7% faster for sequences
  exceeding 250,000 elements
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:04+00:00'
  input_hash: 48267046a2cd3c2dafd87f617d5c4ef5ed5d77ebfb829894328633e510acc540
---

# AlphaDev Discovers Faster Sorting Algorithms

This DeepMind blog introduces AlphaDev, a reinforcement learning system based on AlphaZero that turns sorting into a single-player 'assembly game' and searches for algorithms from scratch at the low-level assembly instruction level. The discovered sorting algorithms made the LLVM libc++ sorting library up to 70% faster for shorter sequences (3-5 elements) and about 1.7% faster for sequences exceeding 250,000 elements; applied to the 9-16 byte range of a hashing function, AlphaDev found an algorithm 30% faster, which was released into the open-source Abseil library. The blog also describes the 'AlphaDev swap and copy moves', instruction sequences that each save a single instruction.

## Practical use

Shows how reinforcement learning can optimize fundamental algorithms at the assembly level and illustrates novel instruction sequences like swap and copy moves; useful for algorithm optimization and low-level compiler-related development.

## Evidence and limitations

The speedup figures are DeepMind's reports in specific test scenarios, and real-world gains depend on usage. The blog notes that optimizing in assembly space becomes limited as algorithms grow, and the team was then exploring optimizing directly in high-level languages like C++.

[Source](https://deepmind.google/blog/alphadev-discovers-faster-sorting-algorithms)
