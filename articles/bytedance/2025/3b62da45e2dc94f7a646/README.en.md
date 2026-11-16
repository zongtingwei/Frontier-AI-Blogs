# Seed-OSS Open-Source Models Release

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-21

ByteDance's Seed team has open-sourced the Seed-OSS-36B model under the Apache-2.0 license, trained on 12T tokens. It natively supports up to 512K context, offers a dynamically adjustable thinking budget to control reasoning length, and is optimized for reasoning, tool use, and agent tasks like problem solving. The release includes two Base versions (with and without synthetic instruction data) plus a post-trained Instruct version; official evaluations claim it matches or approaches the best open-source models of similar size in math, code, reasoning, and long-context handling.

## Practical use

Developers can learn about the 36B model's context length and thinking-budget features for selection comparisons, local deployment experiments, or post-training research; the two Base versions provide a controlled comparison for studying synthetic instruction data's effect on pretraining.

## Evidence and limitations

The benchmark results are officially self-reported with no third-party independent verification; the release is dated 2025-08-21, and later iterations depend on official updates.

[Source](https://seed.bytedance.com/en/blog/seed-oss-open-source-models-release)
