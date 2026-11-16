# Sound and Vision, All in One Take | The Official Release of Seedance 1.5 pro

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-16

ByteDance has released Seedance 1.5 pro, adding joint audio-video generation on top of the vision-only Seedance 1.0, supporting text-to-video and image-to-video with features like audio-visual sync, cinematic camera control (long takes, Hitchcock zoom), multilingual and dialect speech generation (including Sichuanese and Cantonese), and layered environmental sound effects. The architecture uses a unified multimodal MMDiT framework with SFT and audio-video-oriented RLHF post-training, plus multi-stage distillation and quantization parallelism for over 10x end-to-end inference speedup. On the company-built SeedVideoBench 1.5 benchmark, it is claimed to rank among industry leaders in prompt adherence, audio-visual sync, and audio quality.

## Practical use

Useful for understanding joint audio-video generation model architecture (MMDiT, multi-stage data pipeline, audio-video RLHF, distillation acceleration) and how the official evaluation dimensions are set; the text/image-to-video prompt examples can serve as references for writing video generation prompts, and the model card and homepage links allow further verification.

## Evidence and limitations

The evaluation uses a vendor-built benchmark (SeedVideoBench 1.5) with scoring criteria set by the team together with directors, so results are company-reported and lack third-party validation. The company itself acknowledges remaining weaknesses in motion stability, multi-character dialogue, singing scenes, and physical stability in complex motion; the Peking opera example also shows a clear gap in vocal style, makeup, and traditional standards. Architecture and data details are limited to the model card, and the blog description is fairly general.

[Source](https://seed.bytedance.com/en/blog/sound-and-vision-all-in-one-take-the-official-release-of-seedance-1-5-pro)
