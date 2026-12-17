---
article_id: f5e6b06d3ce755631ba3
source_content_hash: 95bdd2e3299802498c43fa23a0658346b2168ce0c04db197869958a82466c902
source_summary_hash: e0e60e55b95da0865bff4bcba5d50884a8fd50987de816f7eddedae796c3a9a3
generated_at: '2026-12-16T12:54:08+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: All evaluations were conducted under the same conditions
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:54:09+00:00'
  input_hash: ac4312d4f50fb3ae8d83eedf1a94f8062f3e61a000934bd9478c3a24360db722
---

# UI-TARS-1.5 Open-Sourced: A Multimodal Agent That Thinks Before Acting

The blog announced the open-source release of UI-TARS-1.5, which used reinforcement learning to add reasoning before action, alongside enhanced visual perception, unified action modeling, and reflective self-evolving training. The team reported SOTA results on seven GUI benchmarks and 61.6% accuracy on ScreenSpotPro. It was also tested on 14 mini-games and MineRL's Mine Blocks and Kill Mobs tasks; under uniform visual-only, first-person, native mouse-and-keyboard Minecraft conditions, the thinking model achieved the highest success rates on both tasks.

## Practical use

It provides a case study in vision-action joint optimization, cross-platform action spaces, System 2 planning, and interaction-trajectory training for GUI agents, as well as evaluation designs for inference-step scaling and dynamic games.

## Evidence and limitations

All results were self-reported in virtual benchmarks, games, and selected browsing scenarios; they do not establish reliability, safety, or broad generalization in real desktop or mobile environments. The release was positioned as a preview of UI-TARS-2.0, while human-level proficiency and improved user experience remained future goals.

[Source](https://seed.bytedance.com/en/blog/bytedance-seed-agent-model-ui-tars-1-5-open-source-achieving-sota-performance-in-various-benchmarks)
