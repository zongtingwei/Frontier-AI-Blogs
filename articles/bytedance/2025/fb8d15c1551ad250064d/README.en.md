# Seedance 1.0 Video Generation Model Technical Report

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-11

The Seedance 1.0 technical report introduces a unified text-to-video and image-to-video model capable of generating 1080p videos with two to three shot transitions within ten seconds. Its methods include precise video captions, a diffusion Transformer with decoupled spatial and temporal layers, multi-shot MM-RoPE, unified task training, three reward models, and video-specific RLHF. TSCD, distillation, and system optimizations enable generation of a five-second 1080p video in 41.4 seconds on an NVIDIA-L20. Artificial Analysis ranked it first in both T2V and I2V at the time, while the team conducted separate manual evaluations using 300 prompts for each task.

## Practical use

It provides a reference for multi-shot data cleaning and captioning, unified T2I/T2V/I2V modeling, composite-reward post-training, and low-NFE inference acceleration, while grounding HD-video latency in a specified hardware setting.

## Evidence and limitations

The 41.4-second result is a team test on an NVIDIA-L20 and cannot be generalized to other hardware or workloads. The third-party rankings reflect leaderboards at that time. The 300-prompt manual evaluation and dimensional results were primarily organized by the team, and the text does not provide complete scores from the figures. Near-lossless acceleration is not independently validated for every scenario.

[Source](https://seed.bytedance.com/en/blog/tech-report-of-seedance-1-0-is-now-publicly-available)
