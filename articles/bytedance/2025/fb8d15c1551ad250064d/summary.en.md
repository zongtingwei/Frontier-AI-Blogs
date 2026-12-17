---
article_id: fb8d15c1551ad250064d
source_content_hash: 97f55263dddf6bf19b2e9831df3696ca4cf2ad8c9de7551788891a31b01b0013
source_summary_hash: ebc3ef7438886b587babb6cf2d6180b06cf7cf5738e789f0260d3f66b3bd4581
generated_at: '2026-12-16T12:53:54+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Seedance 1.0 has optimized both the model algorithms and the underlying
  inference infrastructure
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:53:54+00:00'
  input_hash: b0b184337487668e22b0220190bc350fdd10c517e506671481afbf8e5d941851
---

# Seedance 1.0 Video Generation Model Technical Report

The Seedance 1.0 technical report introduces a unified text-to-video and image-to-video model capable of generating 1080p videos with two to three shot transitions within ten seconds. Its methods include precise video captions, a diffusion Transformer with decoupled spatial and temporal layers, multi-shot MM-RoPE, unified task training, three reward models, and video-specific RLHF. TSCD, distillation, and system optimizations enable generation of a five-second 1080p video in 41.4 seconds on an NVIDIA-L20. Artificial Analysis ranked it first in both T2V and I2V at the time, while the team conducted separate manual evaluations using 300 prompts for each task.

## Practical use

It provides a reference for multi-shot data cleaning and captioning, unified T2I/T2V/I2V modeling, composite-reward post-training, and low-NFE inference acceleration, while grounding HD-video latency in a specified hardware setting.

## Evidence and limitations

The 41.4-second result is a team test on an NVIDIA-L20 and cannot be generalized to other hardware or workloads. The third-party rankings reflect leaderboards at that time. The 300-prompt manual evaluation and dimensional results were primarily organized by the team, and the text does not provide complete scores from the figures. Near-lossless acceleration is not independently validated for every scenario.

[Source](https://seed.bytedance.com/en/blog/tech-report-of-seedance-1-0-is-now-publicly-available)
