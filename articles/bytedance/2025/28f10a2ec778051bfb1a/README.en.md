# Seed1.5-VL Tech Report Released: Multimodal Solutions for Image, Video, GUI, and Games

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-05-13

ByteDance's Seed team released Seed1.5-VL, composed of a 532M-parameter SeedViT, an MLP adapter, and a MoE language model with 20B activated parameters, pretrained on over 3T multimodal data tokens. The company reports SOTA results on 38 of 60 public benchmarks, including 14 of 19 video understanding benchmarks and 3 of 7 GUI agent benchmarks. The tech report details three-stage pretraining, post-training combining rejection sampling with reinforcement learning, and infrastructure such as a multimodal parallel framework.

## Practical use

Readers can learn about VLM data construction, staged training pipelines, mixed-reward reinforcement learning, and parallel training designed for load imbalance between the vision encoder and language model. The blog provides API, GitHub sample code, and tech report links for reproduction or application.

## Evidence and limitations

Performance figures are officially self-reported benchmark results, and the model still has limitations in fine-grained perception (counting, spot-the-difference, spatial relations), complex reasoning, and video event temporal inference. Capability examples in the post are official demos; actual performance should be verified independently.

[Source](https://seed.bytedance.com/en/blog/first-release-of-seed-vlm-tech-report-comprehensive-solutions-for-image-video-gui-and-game)
