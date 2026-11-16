---
article_id: f5e6b06d3ce755631ba3
source_content_hash: a409e1d53371317beaeb0b44fcdcd9202f4f599070dc4aedd54362c3cbdf621f
source_summary_hash: 0afdca238900c6e0bc53bd3b9e5feaa641e7ddb6a19e0bb27c02ace185f45914
generated_at: '2026-11-16T08:45:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: UI-TARS-1.5 achieved a high accuracy of 61.6% in the challenging ScreenSpotPro
  assessment
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:56+00:00'
  input_hash: 8d72747c20be5ddb3fa1c413512fdf5ccf82f2de76cef4cecfdea274aa7b5407
---

# ByteDance Seed Open-Sources UI-TARS-1.5, a Multimodal GUI Agent Model

ByteDance's Seed team announced on 2025-04-17 the open-source release of UI-TARS-1.5, a vision-language model agent enhanced with reinforcement learning for 'think-then-act' reasoning that performs real GUI operations on computers, phones, and browsers. The company reports SOTA results on seven GUI benchmarks, including 61.6% accuracy on ScreenSpotPro versus Claude (27.7%), CUA (23.4%), and the previous best (43.6%). The model was also tested on long-horizon reasoning in 14 poki.com mini-games and Minecraft (MineRL v1.16.5, vision-only input), showing inference-time scaling that improves with interaction rounds.

## Practical use

The open-source code is available on GitHub and illustrates an RL-driven agent architecture (integrated perception, reasoning, memory, and action) and think-then-act strategy. The GUI benchmark comparisons, game evaluations, and four technical directions (visual perception, System 2 reasoning, unified action modeling, self-evolving training) can serve as references for designing GUI agents.

## Evidence and limitations

All performance figures are ByteDance's self-reported results on specific benchmarks (ScreenSpotPro, MineRL v1.16.5, etc.) and may not reflect real-world performance; the model is explicitly not designed for deep research tasks. The blog provides no independent third-party validation, and UI-TARS-1.5 is positioned as a preview of UI-TARS-2.0.

[Source](https://seed.bytedance.com/en/blog/bytedance-seed-agent-model-ui-tars-1-5-open-source-achieving-sota-performance-in-various-benchmarks)
