---
article_id: 3b62da45e2dc94f7a646
source_content_hash: fc0f5f2d831226bf0668c70dd321389d0b2dd33a370c6260848738d740a852b1
source_summary_hash: 7544ab63b984b2bb7c07d6dac67da86b7ae0f11081dc9f7ffe2e56257127d335
generated_at: '2026-11-16T08:45:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: designed for powerful long-context, reasoning, agent and general capabilities
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:53+00:00'
  input_hash: d08ac2e4a47c908eb3ac5ae3e73041b15d5ed37573104605cbc41b6ee5d4c8a6
---

# Seed-OSS Open-Source Models Release

ByteDance's Seed team has open-sourced the Seed-OSS-36B model under the Apache-2.0 license, trained on 12T tokens. It natively supports up to 512K context, offers a dynamically adjustable thinking budget to control reasoning length, and is optimized for reasoning, tool use, and agent tasks like problem solving. The release includes two Base versions (with and without synthetic instruction data) plus a post-trained Instruct version; official evaluations claim it matches or approaches the best open-source models of similar size in math, code, reasoning, and long-context handling.

## Practical use

Developers can learn about the 36B model's context length and thinking-budget features for selection comparisons, local deployment experiments, or post-training research; the two Base versions provide a controlled comparison for studying synthetic instruction data's effect on pretraining.

## Evidence and limitations

The benchmark results are officially self-reported with no third-party independent verification; the release is dated 2025-08-21, and later iterations depend on official updates.

[Source](https://seed.bytedance.com/en/blog/seed-oss-open-source-models-release)
