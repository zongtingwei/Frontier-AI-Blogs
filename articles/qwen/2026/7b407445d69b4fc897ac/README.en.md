# Qwen-Drive-1.0: An Initial Step towards a Vision-Language Foundation Model for Autonomous Driving

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-03

Qwen-Drive-1.0 is built on the natively multimodal Qwen3.5-4B, keeping the pretrained VLM architecture untouched while adding two external modules: a BEV perception head that jointly performs 3D object detection, semantic occupancy prediction, and BEV map segmentation, and a Planning Expert that generates 5-second ego trajectories via flow matching. Training used 2.83 million publicly available samples with unified trajectory formatting, enabling stable 10 Hz prediction. The SFT version averaged 69.43 on driving QA and showed competitive results on open-loop, pseudo-closed-loop, and closed-loop benchmarks such as WOD-E2E and NAVSIM.

## Practical use

Shows how to extend a general-purpose VLM with autonomous driving perception and planning via external modules while preserving its general capabilities; the model and training methods are released on GitHub and Hugging Face for driving-scenario adaptation research.

## Evidence and limitations

The benchmark results are self-reported by the blog, with specific decoding settings and Qwen-Plus used as the LingoQA judge. The authors acknowledge that consistency between textual reasoning and generated trajectories still needs improvement, and the closed-loop AlpaSim score is below Alpamayo-1.5.

[Source](https://qwen.ai/blog?id=qwen-drive-1.0)
