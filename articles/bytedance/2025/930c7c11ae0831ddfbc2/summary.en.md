---
article_id: 930c7c11ae0831ddfbc2
source_content_hash: 096cd11db38e64fb6df8ea872b39a423b3fd442af6036310394b15401c463e57
source_summary_hash: 137468990b81278b11456bcade2c1dc89e777750965553cbf8c5f7e1b615fda1
generated_at: '2026-11-16T08:45:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: joint audio-visual generation, capable of executing a range of tasks
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:54+00:00'
  input_hash: ea7e3d2177a0da958ecbf5831af7e26a8da2f009009020739b9d15eb91cfc4e1
---

# Sound and Vision, All in One Take | The Official Release of Seedance 1.5 pro

ByteDance has released Seedance 1.5 pro, adding joint audio-video generation on top of the vision-only Seedance 1.0, supporting text-to-video and image-to-video with features like audio-visual sync, cinematic camera control (long takes, Hitchcock zoom), multilingual and dialect speech generation (including Sichuanese and Cantonese), and layered environmental sound effects. The architecture uses a unified multimodal MMDiT framework with SFT and audio-video-oriented RLHF post-training, plus multi-stage distillation and quantization parallelism for over 10x end-to-end inference speedup. On the company-built SeedVideoBench 1.5 benchmark, it is claimed to rank among industry leaders in prompt adherence, audio-visual sync, and audio quality.

## Practical use

Useful for understanding joint audio-video generation model architecture (MMDiT, multi-stage data pipeline, audio-video RLHF, distillation acceleration) and how the official evaluation dimensions are set; the text/image-to-video prompt examples can serve as references for writing video generation prompts, and the model card and homepage links allow further verification.

## Evidence and limitations

The evaluation uses a vendor-built benchmark (SeedVideoBench 1.5) with scoring criteria set by the team together with directors, so results are company-reported and lack third-party validation. The company itself acknowledges remaining weaknesses in motion stability, multi-character dialogue, singing scenes, and physical stability in complex motion; the Peking opera example also shows a clear gap in vocal style, makeup, and traditional standards. Architecture and data details are limited to the model card, and the blog description is fairly general.

[Source](https://seed.bytedance.com/en/blog/sound-and-vision-all-in-one-take-the-official-release-of-seedance-1-5-pro)
