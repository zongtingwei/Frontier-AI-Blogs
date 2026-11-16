---
article_id: fb8d15c1551ad250064d
source_content_hash: 745d5b070b6a67ac33c05af38d9def6bb7ba8089cdf0d9a68f835539a9d90245
source_summary_hash: 9cc2d85d7f42eb3225a38d63ef283beb6cb60b343f2d3d8df06338c050f7abf4
generated_at: '2026-11-16T08:45:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Seedance 1.0 can generate high-quality 1080p videos from text and image
  inputs
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:54+00:00'
  input_hash: 467b451a6b5e0ad3af0e9ce9714f8a4736ef99072770dd16395607d01a384933
---

# Tech Report of Seedance 1.0 Is Now Publicly Available

ByteDance's Seed team has released a technical report for Seedance 1.0, a video generation foundation model supporting text-to-video and image-to-video. It can produce 2–3 native multi-shot transitions in a 10-second video, and the team reports that a 5-second 1080p video takes about 41.4 seconds to generate on an NVIDIA L20. Key technical elements include a precise caption model, a DiT architecture with decoupled spatiotemporal layers, multi-shot MM-RoPE, RLHF driven by three types of reward models, and TSCD distillation with system-level inference acceleration.

## Practical use

Readers can learn the full technical pipeline for video generation models in data cleaning, multi-shot narrative modeling, reward model design, and inference acceleration, with the report detailing each module's approach—useful for engineers and researchers in video generation.

## Evidence and limitations

The evaluation data, including Artificial Analysis third-party leaderboard rankings and the team's own 300-prompt human evaluation, comes from the publisher and a third-party platform, reflecting results as of the June 2025 release. The team notes that Veo 3 Preview was evaluated with audio removed, so cross-model comparison conditions warrant caution.

[Source](https://seed.bytedance.com/en/blog/tech-report-of-seedance-1-0-is-now-publicly-available)
