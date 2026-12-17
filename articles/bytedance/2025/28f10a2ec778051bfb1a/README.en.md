# Seed1.5-VL Technical Report: Multimodal Solutions for Images, Video, GUI, and Games

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-05-13

Seed1.5-VL combines a 532M-parameter SeedViT, an MLP adapter, and an MoE language model with 20B active parameters. It was pretrained on more than 3 trillion multimodal tokens in three stages covering alignment, knowledge acquisition, and long-sequence capability, followed by SFT, RLHF, and RLVR. The team reported SOTA results on 38 of 60 public benchmarks, 14 of 19 video benchmarks, and 3 of 7 GUI tasks; its infrastructure also used grouped visual-token load balancing and a custom data loader.

## Practical use

It provides a reference for combining a visual encoder with an MoE language model, post-training with switchable thinking modes, and parallelization and data loading when visual and language computation are imbalanced.

## Evidence and limitations

The results came from the team's public and internal evaluations at the time and are not equivalent to independent replication. The team acknowledged weaknesses in fine-grained perception under irregular layouts, similar colors, or occlusion, high-level reasoning such as Huarong Road and mazes, and determining action and event order in videos.

[Source](https://seed.bytedance.com/en/blog/first-release-of-seed-vlm-tech-report-comprehensive-solutions-for-image-video-gui-and-game)
