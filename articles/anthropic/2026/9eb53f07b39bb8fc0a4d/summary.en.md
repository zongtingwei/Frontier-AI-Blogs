---
article_id: 9eb53f07b39bb8fc0a4d
source_content_hash: 0bcd565f6319f0ca6dd53552923a58400871abc86e6362298356f3f9b8a18d1f
source_summary_hash: 07c68ccdf02d51a0e22d02a770512e2c7fbe9ef00ae1f8833a3c2e56340e24e1
generated_at: '2026-12-23T01:40:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: It can read drawings and screenshots more reliably, it's much better
  at anything visual
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:50+00:00'
  input_hash: 2813bbcf0661f0ea33325bfb0a9b3b976a8ffcb158bb82fb6c8746d6433db98b
---

# Getting the most out of Opus 5.6

This guide explains how Opus 5.6 improves over Opus 5.5 on reading drawing screenshots, 3D/animation/game work, and precise mouse control, and gives five usage tips: hand over complete tasks with a self-check method, provide images directly rather than text descriptions, leave room for follow-up messages, specify the amount of testing, and have Pro users try simple tasks first. It compares the two models on tasks like chess engines, renovation drawing quotes, circuit board revisions, and a 144-piece puzzle, and notes Opus 5.6 runs more self-checks so some tasks take longer, which can be controlled via CLAUDE.md rules or a target duration.

## Practical use

Readers can apply the five tips to adjust their prompts, use the CLAUDE.md example to limit test counts, and consult the blog's task-to-model table to choose between Opus 5.6, Sonnet 5.6, and Fable 5.2; those building their own harnesses can reference the API setup points.

## Evidence and limitations

All comparisons are Anthropic's self-reported results under specific prompts and time limits (mostly 5 runs) and may not generalize; Opus 5.6 does not directly generate images or video, only rendering code. Anthropic acknowledges some benchmarks (e.g., mid-hole changes on circuit boards) may be unfair to Opus 5.5, and computer use is in beta on Team/Enterprise and must be enabled by the owner.

[Source](https://claude.dev/blog/getting-the-most-out-of-opus-5-6)
