# Tech Report of Seedance 1.0 Is Now Publicly Available

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-11

ByteDance's Seed team has released a technical report for Seedance 1.0, a video generation foundation model supporting text-to-video and image-to-video. It can produce 2–3 native multi-shot transitions in a 10-second video, and the team reports that a 5-second 1080p video takes about 41.4 seconds to generate on an NVIDIA L20. Key technical elements include a precise caption model, a DiT architecture with decoupled spatiotemporal layers, multi-shot MM-RoPE, RLHF driven by three types of reward models, and TSCD distillation with system-level inference acceleration.

## Practical use

Readers can learn the full technical pipeline for video generation models in data cleaning, multi-shot narrative modeling, reward model design, and inference acceleration, with the report detailing each module's approach—useful for engineers and researchers in video generation.

## Evidence and limitations

The evaluation data, including Artificial Analysis third-party leaderboard rankings and the team's own 300-prompt human evaluation, comes from the publisher and a third-party platform, reflecting results as of the June 2025 release. The team notes that Veo 3 Preview was evaluated with audio removed, so cross-model comparison conditions warrant caution.

[Source](https://seed.bytedance.com/en/blog/tech-report-of-seedance-1-0-is-now-publicly-available)
