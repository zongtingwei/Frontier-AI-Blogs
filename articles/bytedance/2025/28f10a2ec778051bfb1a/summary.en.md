---
article_id: 28f10a2ec778051bfb1a
source_content_hash: 1321b90d780fefd4b65ef971c84768e30eb0a3ed70958010cffe94898ee2902c
source_summary_hash: 292e1a041c881d15bf504c374eef7655169d8085ebf1e8c068497a6040b1329f
generated_at: '2026-12-16T12:54:01+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The pre-training of Seed1.5-VL is divided into three phases
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:54:02+00:00'
  input_hash: fb134b687e8219032eb47bde14dcb784ddbbc12701de434dc3c01bfe413758ca
---

# Seed1.5-VL Technical Report: Multimodal Solutions for Images, Video, GUI, and Games

Seed1.5-VL combines a 532M-parameter SeedViT, an MLP adapter, and an MoE language model with 20B active parameters. It was pretrained on more than 3 trillion multimodal tokens in three stages covering alignment, knowledge acquisition, and long-sequence capability, followed by SFT, RLHF, and RLVR. The team reported SOTA results on 38 of 60 public benchmarks, 14 of 19 video benchmarks, and 3 of 7 GUI tasks; its infrastructure also used grouped visual-token load balancing and a custom data loader.

## Practical use

It provides a reference for combining a visual encoder with an MoE language model, post-training with switchable thinking modes, and parallelization and data loading when visual and language computation are imbalanced.

## Evidence and limitations

The results came from the team's public and internal evaluations at the time and are not equivalent to independent replication. The team acknowledged weaknesses in fine-grained perception under irregular layouts, similar colors, or occlusion, high-level reasoning such as Huarong Road and mazes, and determining action and event order in videos.

[Source](https://seed.bytedance.com/en/blog/first-release-of-seed-vlm-tech-report-comprehensive-solutions-for-image-video-gui-and-game)
