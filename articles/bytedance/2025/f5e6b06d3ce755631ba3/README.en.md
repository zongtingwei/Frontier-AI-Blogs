# ByteDance Seed Open-Sources UI-TARS-1.5, a Multimodal GUI Agent Model

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-04-17

ByteDance's Seed team announced on 2025-04-17 the open-source release of UI-TARS-1.5, a vision-language model agent enhanced with reinforcement learning for 'think-then-act' reasoning that performs real GUI operations on computers, phones, and browsers. The company reports SOTA results on seven GUI benchmarks, including 61.6% accuracy on ScreenSpotPro versus Claude (27.7%), CUA (23.4%), and the previous best (43.6%). The model was also tested on long-horizon reasoning in 14 poki.com mini-games and Minecraft (MineRL v1.16.5, vision-only input), showing inference-time scaling that improves with interaction rounds.

## Practical use

The open-source code is available on GitHub and illustrates an RL-driven agent architecture (integrated perception, reasoning, memory, and action) and think-then-act strategy. The GUI benchmark comparisons, game evaluations, and four technical directions (visual perception, System 2 reasoning, unified action modeling, self-evolving training) can serve as references for designing GUI agents.

## Evidence and limitations

All performance figures are ByteDance's self-reported results on specific benchmarks (ScreenSpotPro, MineRL v1.16.5, etc.) and may not reflect real-world performance; the model is explicitly not designed for deep research tasks. The blog provides no independent third-party validation, and UI-TARS-1.5 is positioned as a preview of UI-TARS-2.0.

[Source](https://seed.bytedance.com/en/blog/bytedance-seed-agent-model-ui-tars-1-5-open-source-achieving-sota-performance-in-various-benchmarks)
